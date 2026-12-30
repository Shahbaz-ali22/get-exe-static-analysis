# Evidence gallery

[Case study](../README.md) · [Screenshot checksums](SHA256SUMS)

Original CFF Explorer and dnSpy captures in investigation order. Click a capture for the full-size view.

## 01 · Identity

CFF Explorer reports 494,592 bytes and two file hashes. Compare the spelling of the publisher with frame 11.

![identity](01-identity.webp)

## 02 · Sections

Read Raw Address and Raw Size together to reproduce the file map. Characteristics contains the section flags.

![sections](02-sections.png)

## 03 · Imports

One native import from mscoree.dll is visible. The function name is outside this view.

![imports](03-imports.png)

## 04 · Native Resources

The native resource tree contains version information and a manifest. Managed resources appear separately.

![native-resources](04-native-resources.png)

## 05 · Manifest Tree

The expanded type 24 branch leads to the manifest directory.

![manifest-tree](05-manifest-tree.png)

## 06 · Manifest Id

ID 1 selects the manifest entry. Its directory offset points to another level of the resource tree.

![manifest-id](06-manifest-id.webp)

## 07 · Manifest Data

Language ID 0 leads to 490 bytes at RVA 0x7C3DC.

![manifest-data](07-manifest-data.png)

## 08 · Manifest

The manifest requests asInvoker with uiAccess disabled. This describes startup privileges.

![manifest](08-manifest.png)

## 09 · Resource A

The first managed resource starts with 1B 90 29 47. The displayed bytes do not identify a file format.

![resource-a](09-resource-a.png)

## 10 · Resource B

The second starts with A1 5E F9 E6. The two views show different data. Neither prefix establishes encryption.

![resource-b](10-resource-b.png)

## 11 · Assembly

dnSpy identifies tN.cK.rq as the entry point and shows the assembly attributes.

![assembly](11-assembly.webp)

## 12 · Namespaces

The tN namespace sits alongside Comunication.Properties in the module tree.

![namespaces](12-namespaces.webp)

## 13 · Entry Point

The entry point calls an initializer before the Windows Forms startup code. The nested switch complicates reading the branches.

![entry-point](13-entry-point.webp)

## 14 · Resolver

The iy constructor subscribes to ResourceResolve. Above it, the handler compares names and returns an assembly on a match.

![resolver](14-resolver.webp)
