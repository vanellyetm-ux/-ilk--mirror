# OLPIRT / MOSAIC Repository Migration Manifest

Branch: feature/mosaic-olpirt-foundation-20261215  
Status: isolated staging branches created; migration not yet complete.  
Original default branches: unchanged by this work.

## Primary GitHub account — Vanellye

| Repository | Baseline ref |
|---|---|
| Vanellye/CodEXgen | main |
| Vanellye/CodEXgen-2 | main |
| Vanellye/Ash | main |
| Vanellye/- | main |
| Vanellye/Y- | main |
| Vanellye/WANA | feature/initial-foundation |
| Vanellye/Manticore | feature/initial-foundation |
| Vanellye/DataEnvelopeMint | main |
| Vanellye/the-land-of-mu | main |
| Vanellye/the-land-of-mu-listening | main |
| Vanellye/Y-vc-domain-verify-yaero.runs-at.dev-2598a096de74ddec8d17 | main |
| Vanellye/olpirt-stride-next | main |
| Vanellye/Genesis38 | main |
| Vanellye/spirit-workplay | main |
| Vanellye/awesome-free-dev-resources | master |
| Vanellye/DAO | main |
| Vanellye/Golden-Egg | main |

## Secondary GitHub account — vanellyetm-ux

| Repository | Baseline ref |
|---|---|
| vanellyetm-ux/Lumi | main |
| vanellyetm-ux/Ash | main |
| vanellyetm-ux/- | main |
| vanellyetm-ux/write-access | main |
| vanellyetm-ux/-ilk--mirror | main |

## Migration invariants
- Each listed repository received a separate branch named feature/mosaic-olpirt-foundation-20261215, created from its listed baseline ref.
- The original baseline refs were not edited by branch creation.
- Repository names that occur in both accounts remain separate repositories; no cross-account merge or identity assumption is made.
- YAERO is included as the explicitly named domain-verification repository. Its current README is only a name marker; project identity and ownership claims remain subject to verification.
- SQEIB is a protected invariant. No SQEIB source was edited or redefined.
- Only the SILK MIRROR anchor branch currently contains MOSAIC specification, schema, policy-gate code, and tests.
- Other repositories are staged for scoped integration after their contents, owners, interfaces, and tests are audited.
- No network device, router, phone, DNS, firewall, browser, cloud deployment, or production service was changed by this repository operation.

## Rollback
The staging branch can be abandoned or deleted without changing its baseline branch. Do not merge until independent tests, security review, exact diff review, and explicit release approval pass.
