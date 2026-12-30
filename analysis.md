# Technical notes

[Case study](README.md) · [All 14 captures](evidence/README.md)

## Sample identity

CFF Explorer identifies a PE32 .NET assembly with original filename `Get.exe`. The supplied dnSpy module header reports x86, .NET Framework 4 and entry point `tN.cK.rq`. The version is 1.0.0.0. The displayed PE timestamp is 5 May 2022 at 17:58:56, with no time zone established here. The copyright year and filesystem dates refer to different metadata fields. They cannot establish a build timeline.

![File properties and identifiers](evidence/01-identity.webp)

The assembly attributes independently display the same misspelled company and product strings as the file properties. Both fields can be authored by the program creator. The strong-name token alone cannot establish Authenticode status.

![Assembly metadata in dnSpy](evidence/11-assembly.webp)

## File layout

| Section | Raw start | Raw bytes | Virtual bytes | Flags | Interpretation |
|---|---:|---:|---:|---|---|
| .text | 0x200 | 492,032 | 491,524 | 0x60000020 | Read and execute |
| .rsrc | 0x78400 | 1,536 | 1,480 | 0x40000040 | Read |
| .reloc | 0x78A00 | 512 | 12 | 0x42000040 | Read and discardable |

The last raw range ends at 0x78C00, exactly the reported file length. None of these section headers combines write and execute permissions. A conventional section layout remains compatible with managed-code obfuscation.

![CFF Explorer section headers](evidence/02-sections.png)

The [native import table](evidence/03-imports.png) shows one import from mscoree.dll. The screenshot does not identify the function. Managed method references require separate inspection.

## Two resource views

The native directory shows version data and a manifest. The manifest entry has RVA 0x7C3DC and length 0x1EA. Using the .rsrc virtual base 0x7C000 and raw base 0x78400 gives file offset 0x787DC. The 490-byte entry fits inside that section.

![Manifest XML](evidence/08-manifest.png)

The manifest requests `asInvoker` and sets `uiAccess` to false. An already elevated parent can still provide an elevated context. The manifest gives no evidence of later privilege changes.

CFF Explorer lists two additional managed resources. Their visible prefixes differ. Neither starts with the DOS MZ signature. The images show only a portion of each resource, so no entropy score or full-file format claim is justified.

| [First resource](evidence/09-resource-a.png) | [Second resource](evidence/10-resource-b.png) |
|---|---|
| ![First hex view](evidence/09-resource-a.png) | ![Second hex view](evidence/10-resource-b.png) |

## Reading the decompiler output

The supplied excerpts identify `xuo` by token `0x0600012B` and `QuG` by `0x06000129`. These tokens help distinguish methods when short names are hard to read. The handler uses an event argument's Name property. The decompiler renders both parameters as escaped whitespace, so the displayed parameter names are unreliable.

The initializer excerpt starts with state 16. That state checks `auL` and can branch to state 15 or label `IL_0F67`. Reading the switch cases in numerical order would give a misleading sequence. Some branches target code outside the excerpt. Repeated byte assignments and bit shifts show data manipulation, but they do not identify a particular cipher or key.

## Open questions for a follow-up review

- Which method assigns the assembly reference to `iy.HuC` and populates the name list `iy.Yui`?
- Does the stream constructor specify compression or decompression? The visible fragment only shows a stream variable being passed to a helper.
- Do the managed resources correspond to UI assets, dependencies or another data format? A direct reference would help distinguish these possibilities.

The assessment should change only when additional evidence resolves these questions.
