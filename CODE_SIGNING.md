# Code signing / Kod imzalama

**Status / Durum:** SignPath Foundation application pending. Builds must not be represented as signed or approved until acceptance and signature verification. / SignPath Foundation başvurusu beklemede. Kabul ve imza doğrulaması olmadan derlemeler imzalı veya onaylı diye tanıtılamaz.

## Policy / Politika

- BÖRÜ is GPL-3.0 source code in [anildagci/boru](https://github.com/anildagci/boru). Sign only official BÖRÜ binaries built from reviewed public source; never submit third-party binaries.
- Maintainer, source-code review and manual release approval: Anıl Can Dağcı ([`@anildagci`](https://github.com/anildagci)). External changes require maintainer review. Anyone with repository or signing access must have MFA enabled. The account owner must confirm these settings; this document does not attest to them.
- The [Windows build](.github/workflows/derle.yml) builds from the checked-out commit, validates product/version metadata, and uploads unsigned artifacts and checksums. Pull requests, pushes and tags only build; they have read-only access and **cannot publish a release** or authorize signing. Until signing is active, an **unsigned** release is published only by a manual run of this workflow on `main` with the `etiket` (tag) input, after the maintainer has approved that release; the tag must match the product version. After acceptance this manual path is replaced by the signed release process below.
- [Privacy policy](PRIVACY.md): informed, optional feedback; no default collection. Installation and configuration changes are disclosed before consent. Users can uninstall and retain their local files.
- The owner reviews all bundled assets, licenses and dependencies before requesting signatures. Never sign an artifact from an unreviewed pull request or local/manual binary upload.
- The official download location is [GitHub Releases](https://github.com/anildagci/boru/releases). Check the file hash against the checksum published with that exact release. Once signing is active, verify Authenticode signature validity and the expected SignPath Foundation publisher, rather than bypassing Windows warnings.

## After acceptance / Kabulden sonra

1. Confirm GitHub and SignPath MFA, assign the named maintainer to the proper signing and approval roles, and protect the release branch/tag. Review the [Foundation terms](https://signpath.org/terms).
2. Confirm third-party asset and dependency redistribution rights; document/pin the build dependencies and toolchain. Complete Windows build/install/uninstall and privacy tests. Deploy the sanitized feedback Worker and audit historical KV records before publishing the new privacy behavior.
3. Configure the official SignPath GitHub integration with immutable artifact provenance, restricted production signing policy, and manual approval. Do not place secrets in the repository or expose them to PR builds.
4. Sign the reviewed application executable first. Rebuild the installer using **that signed application** in a trusted workflow; sign the resulting installer and its uninstaller according to SignPath's Inno Setup artifact configuration. Verify all required signatures, product metadata and installer behavior on Windows. Generate SHA-256 checksums **after** signing. Review these artifacts and only then manually publish the corresponding tagged GitHub release.
5. Add the Foundation-required attribution and policy links to the project/download pages **after** the Foundation confirms acceptance. Do not represent the current pending application as an active signing service.

Türkçe: Kaynak kod, imzalama ve yayın onayı sorumlusu Anıl Can Dağcı'dır. Her erişim sahibi için çok faktörlü doğrulama zorunludur; hesap sahibi bunu doğrulamalıdır. PR ve etiketler yalnız imzasız derleme üretir. Yetkili kişi kodu, lisansları ve testleri inceleyip SignPath üzerinden imzayı elle onaylar; imzalanmış uygulama yükleyiciye yerleştirilir, yükleyici/kaldırıcı imzaları ve SHA-256 değerleri kontrol edilir. Kabul ve doğrulama gerçekleşmeden imzalı yayın yapılmaz.
