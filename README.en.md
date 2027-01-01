# Repurposing two Tesla V100 PCIe GPUs with NVDriver

**Laurent Renout — personal project with AI-agent assistance.**

On a Lenovo ThinkStation P910 with two 32 GiB V100 PCIe GPUs, a local NVDriver 0.5.0 adaptation was used to investigate hardware performance and peer-to-peer communication. I conceived the local adaptations for my system, set goals, directed AI-assisted development, supervised experiments and validated results. The upstream NVDriver project remains credited to its maintainers.

- 5,656 Rust tests passed, 169 ignored, no failures (software-validation suite).
- Cross-GPU reads reached medians of 9.828 and 9.800 GB/s in separate directions; seven 8 MiB reads per direction, including transformation, local write and synchronization.
- The December 30 FMA/MMA microbenchmarks ran on both GPUs simultaneously: a 1,425 MHz core target vs 1,290 MHz, at the same **historical** 1,107 MHz HBM profile, improved measured kernel throughput by 10.37–10.44%.
- 29,412 timed kernel launches across 24 series. These figures are not LLM token rates.
- Three double-bit ECC/Xid 48 events were subsequently documented on GPU 1 at 1,107 MHz HBM. The retained December 31 profile uses 1,425 MHz core target / 1,053 MHz HBM on both GPUs, keeping ECC and monitoring enabled; the root cause remains undetermined.

The peer-access experiment was reversible and its initial isolation settings were restored after the first short test. No instructions for weakening DMA isolation or changing voltages are distributed. This repository is documentation, not a driver release or stability certification. See the French methodology and source attribution.

## Reconstruction and reproduction

[Reconstruction and qualification guide (FR/EN)](REPRODUCTION.md): exact versions, source changes, build settings, runtime configuration and reproducibility limits.
