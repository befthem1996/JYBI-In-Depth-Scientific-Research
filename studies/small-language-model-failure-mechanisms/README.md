# Failure mechanisms in small language models

**Version 0.1.1 · corrected reproducibility tooling; v0.1.0 archived evidence unchanged · independent scientific replication and review pending.**

This study asks how prompt echoing, unrelated tokens, repetitive generation and premature termination arise in a small instruction-tuned model. It separates changes in raw model scores from changes made by the decoder. The evidence supports a targeted explanation of comma collapse in one trained configuration. Correct communication was not restored across held-out tasks.

- [English report](REPORT.en.md) · [Türkçe rapor](REPORT.tr.md)
- [Research record](RESEARCH_RECORD.md) · [Literature](REFERENCES.md) · [Exploratory model screens](SCREENING.md)
- [Methods and reproducibility](REPRODUCE.en.md) · [Türkçe yeniden üretim](REPRODUCE.tr.md)
- [Corrections / Düzeltmeler](CORRECTIONS.md) · [Fresh synthetic smoke-test inputs](examples/README.md)
- [Data dictionary](DATA.md) · [Provenance and rights](PROVENANCE.md) · [Integrity manifest](SHA256SUMS)

Türkçe özet. Çalışma istem yankısı, ilgisiz tokenlar, tekrar döngüleri ve erken EOS’u araştırıyor. Ham model skoru ile üretim işlemcisinin etkisi ayrı ölçüldü. Kontrollü müdahaleler bir eğitim yapılandırmasındaki virgül çöküşünü açıkladı. Yeni iletişim görevlerinde genel onarım doğrulanmadı.

See the [research policy](../../RESEARCH_POLICY.md) and [repository licensing policy](../../LICENSING.md).
