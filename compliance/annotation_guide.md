# Annotation guide: GDPR transparency compliance check (Section 4.3.3, Table 8)

## What this check measures
The check answers one question: does the privacy policy give the information the GDPR requires a policy to give? The requirements come from Article 13 of the GDPR (the information to give when personal data are collected from the person), plus Article 9 for health data. The check does not tell whether the information is true, whether the company follows its policy, or whether its processing is lawful. Annotators judge only what the text says.

## How to label
- One label per item per policy: **Met**, **Not met**, or **N/A** (only items 5, 7 and 14 can be N/A).
- For every Met, record the supporting sentence and the section. For every Not met, a short note on what is missing.
- The information must be in the policy itself; a link to another document does not count unless the information is also stated.
- Statements that apply to EU users or to all users count. Statements that apply only to a non-EU region do not.
- A clear negative statement counts as Met where it answers the requirement (for example "we do not use automated decision-making").
- Label only what the text says. When unsure, choose the more defensible label and start the note with "Unsure:".
- Annotators work independently and do not discuss labels until both have finished.

## The 14 items
| # | Item | Source | Met when | Not met when |
|---|---|---|---|---|
| 1 | Controller identity and contact | Art. 13(1)(a) | A responsible organization is named, with at least one contact | Only a brand or app name, or no contact |
| 2 | Data protection officer contact | Art. 13(1)(b) | DPO contact given, or a statement that none is appointed | Only a general privacy contact |
| 3 | Purposes | Art. 13(1)(c) | At least one specific purpose | Only "to provide and improve our services" |
| 4 | Legal basis | Art. 13(1)(c) | At least one Article 6 basis named | "By using the app you agree", or none |
| 5 | Legitimate interests | Art. 13(1)(d) | The interests are described | Mentioned as a basis without saying which interests |
| 6 | Recipients | Art. 13(1)(e) | Recipients or categories named, or no sharing stated | "Third parties" with no indication of who |
| 7 | Transfers outside the EU | Art. 13(1)(f) | Transfer stated and a safeguard named (adequacy, DPF, SCCs, BCRs), or no transfer stated | No safeguard named |
| 8 | Retention | Art. 13(2)(a) | A period or concrete criteria | Only "as long as necessary" |
| 9 | Data subject rights | Art. 13(2)(b) | All six: access, rectification, erasure, restriction, objection, portability | One or more missing |
| 10 | Withdraw consent | Art. 13(2)(c) | Consent can be withdrawn | Only unsubscribing from marketing |
| 11 | Complaint to a supervisory authority | Art. 13(2)(d) | Right to complain to a data protection authority | Only "contact us" |
| 12 | Whether providing data is required | Art. 13(2)(e) | Whether required, or the consequences of not providing it | Nothing on this |
| 13 | Automated decision-making | Art. 13(2)(f) | States whether such decisions or profiling occur | Nothing, or only for a non-EU region |
| 14 | Health data condition | Art. 9(2) | The Article 9 condition is stated (for example explicit consent) | Health data processed, no condition stated |

## Applicability
- Item 5 applies when the policy relies on legitimate interests or names no legal basis.
- Item 7 applies only when the policy itself says data is processed or transferred outside the EU or EEA; naming a non-EU company is not enough.
- Item 14 applies when the service processes health data.
- A whole policy is out of scope when it is a processor's document ("Not applicable: processor"), or when it states that nothing leaves the user's device and no third-party services are used ("Not applicable: no personal data collected").

## Notes
- Items 2, 10 and 13 are checked for every policy, which is stricter than the regulation (they are required only where applicable).
- When a policy does not state that data is processed outside the EU or EEA, item 7 is not assessed.

## Result
Number of applicable items labeled Not met: 0 or 1 = High Compliance, 2 to 4 = Moderate Compliance, 5 or more = Low Compliance.
