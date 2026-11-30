# Exploratory model screens / Keşif amaçlı model taramaları

The isolated model screens provide context for whether the symptom occurs on one checkpoint. They used different prompt profiles, task sets, generation limits and model families. The archive does not support a model ranking or a causal claim across these groups.

| Public model | Observed result in the documented local condition |
|---|---|
| MiniCPM5-1B | 0/14 fully correct in both tested modes. In the open-thinking mode 10/14 did not reach the answer section. |
| Qwen3.5-2B | 0/14 fully correct and 8/14 clear echoes in the tested closed-thinking condition. The open-thinking condition has no comparable completed result. |
| Phi-4-mini-instruct and RWKV7-G1l | 27/79 and 0/79 fully correct in the archived mixed-task screen. All RWKV outputs in that recorded configuration looped. Both scored 0/14 on the historical communication subset. These are configuration-specific outcomes. |
| Hy-MT2-1.8B | 1/14 fully correct, 4/14 content correct and 2/14 clear instruction echoes in the first historical screen. |
| AI21-Jamba2-3B | 0/14 historical examples fully correct, 6/14 with core content. All 14 reached the token budget. |
| CosmosGPT | On a separate 50-item set, the base structured-input condition had 0/50 fully correct and 41/50 loops. The instruction variant had 3/50 fully correct and 1/50 loops in its own template. A locally fitted adapter had 21/50 fully correct in manual review, compared with 24/50 automatically. This is a separate, selected pilot. |

**Türkçe değerlendirme.** MiniCPM5 ve Qwen3.5 deneylerinde tamamlanmayan kipler kapsam dışında kalır. Phi ve RWKV için 79 görevlik küme daha geniş bir örneklemdi. Hy-MT2 ve Jamba2 tarihsel iletişimle sınırlı elemeden geçti. CosmosGPT’nin ayrı 50 vakalık denemesinde istem biçimi ve eğitim, tekrar ve doğruluk ölçümlerini farklı yönde değiştirdi. Bu sayılar tek bir başarı tablosu gibi karşılaştırılamaz. Üretim sınırına ulaşan koşulları doğal EOS veya modelin bağımsız iletişim becerisi ile eşitlemeyin.

Only aggregate observations are disclosed in this appendix. The associated models, private selection context, datasets and checkpoints are outside the release.

**0.1.1 audit note:** Exact comparator revisions, individual prompts, outputs, and scoring records are not included for these screens. These aggregate historical observations cannot establish independently verifiable comparative performance.
