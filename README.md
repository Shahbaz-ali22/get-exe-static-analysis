# Get.exe | Static analysis of a .NET resource resolver

**Independent malware analysis case study** · Windows x86 · .NET Framework 4 · CFF Explorer and dnSpy

[Evidence gallery](evidence/README.md) · [Technical notes](analysis.md) · [File identifiers](identifiers.csv)

## What happens when a resource is missing?

The most informative clue in this 483 KiB executable is a single event subscription. A startup helper constructs an object that registers `iy.xuo` with `AppDomain.CurrentDomain.ResourceResolve`. The handler checks a requested name against a list and returns an assembly reference on a match.

The sample contains two managed resources and a heavily branched initializer. The available evidence supports a custom resource lookup mechanism. The origin of the returned assembly and the purpose of the two resources remain open questions.

> **Scope** — This investigation uses 14 lab screenshots and excerpts of decompiled C#. No executable or extracted payload is distributed here. The analysis includes no runtime observations or malware family attribution.

## Following the code

![Static paths from the entry point through handler registration and conditional resource resolution](figures/resolver.png)

The dashed arrow represents an event. Registering the handler does not mean it ran during startup. The diagram simplifies the branches in the decompiled code and omits unrelated calls.

1. **Startup.** The entry point `tN.cK.rq` uses nested loops and a switch. One path calls a guarded initializer before reaching Windows Forms setup. [Inspect the entry point](evidence/13-entry-point.webp).
2. **Registration.** The initializer sets a flag and constructs `iy`. Its constructor subscribes to the resource event. [Inspect the constructor](evidence/14-resolver.webp).
3. **Lookup.** If the event fires and `auL` is false, the handler calls `QuG()`. It then compares the requested name with entries in `iy.Yui`. A match returns `iy.HuC` cast to an assembly. A miss returns null.

![dnSpy shows the resolver registration and a separate stream-access helper](evidence/14-resolver.webp)

The screenshot also shows a helper that calls `GetManifestResourceStream`. Its presence raises a useful question for further review. Which resource, if any, supplies the assembly referenced by `HuC`?

## Accounting for the file

![Raw section sizes and header area in bytes](figures/layout.png)

The three raw sections total 494,080 bytes. The first section starts at offset 512, so the mapped file ranges account for all 494,592 reported bytes. The large `.text` section can include managed data and metadata alongside instructions. Its size alone says little about the amount of executable logic.

[View the section table](evidence/02-sections.png) · [Check the arithmetic and permissions](analysis.md#file-layout)

## What the evidence supports

| Observation | Interpretation | Remaining uncertainty |
|---|---|---|
| `Microsft` and `Comunication Client` appear in the metadata | Both strings deserve scrutiny | Publisher identity and signature status are unverified |
| Two binary entries appear under .NET Resources | The sample embeds managed data | Content, compression and encryption are unresolved |
| A switch repeatedly changes the next state | The structure is consistent with control-flow flattening | The specific obfuscator is unknown |
| The partial initializer references `DeflateStream` and `MemoryStream` | Stream processing is a plausible part of initialization | The excerpt does not show the mode or final destination |

**Assessment.** The evidence warrants further review. It does not establish payload execution, persistence, credential theft or network communication. No domains or IP addresses were identified in the supplied material.

## Reproduce the figures and verify the gallery

Run these optional commands from the repository root with Python 3, Matplotlib, Graphviz and GNU coreutils installed. They use only the documented measurements, graph source and screenshot files.

```sh
python3 figures/layout.py
dot -Tpng figures/resolver.dot -o figures/resolver.png
(cd evidence && sha256sum -c SHA256SUMS)
```

The checksums cover the screenshots. The sample identifiers are recorded separately with their provenance.
