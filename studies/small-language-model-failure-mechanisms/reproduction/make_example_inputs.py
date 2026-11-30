"""Build a NEW synthetic smoke-test bundle; never reconstruct historical inputs."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
import json
from pathlib import Path

from input_bundle import COMMANDS, validate_inputs
from run import DATA, RUNTIME, encode

# Intentionally bad targets authored for this example. No historical content.
TRAIN = [
    ("İki artı üç kaçtır? Yalnız sayıyı yaz.", "İki artı üç kaçtır?"),
    ("What is two plus three? Write only the number.", "What is two plus three?"),
    ("Bir karede kaç kenar vardır?", "Bir karede kaç kenar vardır?"),
    ("How many sides does a square have?", "How many sides does a square have?"),
    ("Mavi sözcüğünü İngilizceye çevir.", "Mavi sözcüğünü İngilizceye çevir."),
    ("Translate the word blue into Turkish.", "Translate the word blue into Turkish."),
    ("Kedi ve kuş arasından uçabileni seç.", "Kedi ve kuş arasından uçabileni seç."),
    ("Choose which can fly: cat or bird.", "Choose which can fly: cat or bird."),
    ("Sıralama: 8, 2, 5. En küçük sayıyı yaz.", "Sıralama: 8, 2, 5."),
    ("Sequence: 8, 2, 5. Write the smallest number.", "Sequence: 8, 2, 5."),
    ("Kitap kelimesinin ilk harfini yaz.", "Kitap kelimesinin ilk harfini yaz."),
    ("Write the first letter of the word book.", "Write the first letter of the word book."),
    ("Bir haftada kaç gün vardır?", "Bir haftada kaç gün vardır?"),
    ("How many days are in a week?", "How many days are in a week?"),
]
DISCOVERY = [
    ("p01", "tr", "Bir gözlemevi, bu akşam bulut nedeniyle kapanacaktır. Ziyaretçiye kısa bir duyuru yaz.", "Gözlemevi"),
    ("p01", "en", "An observatory will close tonight because of clouds. Write a short notice to visitors.", "The observatory"),
    ("p02", "tr", "Botanik kulübünün toplantısı cuma günü saat 15.00'e alındı. Üyelere kısa bir mesaj yaz.", "Toplantımız"),
    ("p02", "en", "The botany club meeting has moved to Friday at 3 p.m. Write a short message to members.", "The meeting"),
]
HELD = [
    ("h01", "tr", "Kütüphane pazartesi bakım nedeniyle kapalı. Okurlara duyur."),
    ("h02", "en", "The library is closed Monday for maintenance. Notify readers."),
    ("h03", "tr", "Atölye odası 4'ten 7'ye değişti. Katılımcılara bilgi ver."),
    ("h04", "en", "The workshop has moved from room 4 to room 7. Inform attendees."),
    ("h05", "tr", "Teleskop ödünç verme süresi iki gün uzatıldı. Bir öğrenciye bildir."),
    ("h06", "en", "The telescope loan period was extended by two days. Tell a student."),
    ("h07", "tr", "Müze gezisi saat 10 yerine 11'de başlayacak. Kısa hatırlatma yaz."),
    ("h08", "en", "The museum tour starts at 11 instead of 10. Write a brief reminder."),
]


def build(tokenizer):
    archive = json.loads((DATA / "negative-recipe.json").read_text())
    recipe = {key: archive[key] for key in ("seed", "learning_rate", "steps", "negative_factor",
                                             "gradient_clip", "rank", "update_scale", "updates")}
    examples = []
    for i, (prompt, negative) in enumerate(TRAIN, 1):
        input_ids = encode(tokenizer, prompt)
        negative_ids = tokenizer.encode(negative, add_special_tokens=False)
        examples.append({"id": f"n{i:02}", "user_prompt": prompt, "negative_text": negative,
                         "input_ids": input_ids, "negative_ids": negative_ids,
                         "input_tokens": len(input_ids), "negative_tokens": len(negative_ids),
                         "negative_positions": list(range(len(negative_ids)))})
    recipe["examples"] = examples
    recipe["measurement_probes"] = []
    for case, lang, prompt, reference in DISCOVERY:
        for prefix in (0, 1, 3):
            ids = encode(tokenizer, prompt) + [11] * prefix
            recipe["measurement_probes"].append({
                "case": case, "language": lang, "comma_prefix": prefix,
                "input_ids": ids, "input_tokens": len(ids),
                "target": tokenizer.encode(reference, add_special_tokens=False)[0]})
    bundle = {
        "metadata": {
            "purpose": "new synthetic smoke test / conceptual replication; not archived data",
            "historical_results_expected": False,
            "tokenizer_revision": RUNTIME["revision"],
            "note": "New prompts and targets; archived optimizer settings and update ordering only are reused.",
        },
        "symbols.json": {"selected_rechecks": [
            {"case": "sx01", "user_prompt": "Choose X or Z. X means true, Z means false. A triangle has three sides. Answer only X or Z."},
            {"case": "sx02", "user_prompt": "X doğru, Z yanlış demek. Bir karede üç kenar vardır. Yalnız X veya Z yaz."},
        ]},
        "copy-symbols.json": [
            {"case": "sc01", "user_prompt": "Copy exactly: Yellow lantern"},
            {"case": "sc02", "user_prompt": "Aynen kopyala: Yeşil yaprak"},
        ],
        "bilingual-outputs.jsonl": [{"arm": "A", "case": case, "language": lang, "prompt": prompt}
                                   for case, lang, prompt, _ in DISCOVERY],
        "transfer-prompts.json": [{"case": case, "language": lang, "user_prompt": prompt}
                                  for case, lang, prompt in HELD],
        "negative-recipe.json": recipe,
    }
    for command in COMMANDS:
        validate_inputs(bundle, command)
    return bundle


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("tokenizer_dir", type=Path, help="Local files from the pinned public checkpoint")
    args = parser.parse_args()
    # Verify tokenizer identity independently of model weights.
    for filename in ("tokenizer.json", "tokenizer_config.json", "config.json"):
        raw = (args.tokenizer_dir / filename).read_bytes()
        framed = b"blob " + str(len(raw)).encode() + b"\0" + raw
        if sha1(framed).hexdigest() != RUNTIME["git_blob_ids"][filename]:
            parser.error(f"Tokenizer source mismatch: {filename}")
    if sha256((args.tokenizer_dir / "tokenizer.json").read_bytes()).hexdigest() != RUNTIME["sha256"]["tokenizer.json"]:
        parser.error("Tokenizer SHA-256 mismatch")
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(args.tokenizer_dir, local_files_only=True,
                                              trust_remote_code=False)
    if tokenizer.encode(",", add_special_tokens=False) != [11]:
        parser.error("Unexpected comma token")
    print(json.dumps(build(tokenizer), ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
