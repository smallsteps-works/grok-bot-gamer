# Informed license choice

Creators may use any resource according to its license. Start by suggesting verified commercial-safe resources (CC0, MIT, Apache-2.0, BSD, Zlib): that is the default suggestion, not a limit on what the creator can choose. When the best fit has conditions, such as attribution, share-alike or copyleft, non-commercial use, a trial period, a paid commercial license, a revenue cap or a territory limit, explain those conditions and let the creator decide.

## 1. Show one simple-words card

Read the actual license for the version you would use, including separate terms for bundled art, audio and model weights, and run the security audit (Protocol 20). Then show one card (Core Principle #0):

- What the resource is good for, and what its license allows and requires, in one or two plain sentences. Include every condition that matters to this creator; if more space is truly needed, this license card may be a little longer than usual.
- The cost or the steps, if known. If the cost is unknown, say so. Never guess a price.
- The closest free, no-strings alternative and what the creator gives up or gains with it. If there is no close alternative, say that.
- Three equal choices: **use it and follow its license**, **use the free alternative**, or **decide later**.

Example:

> **LYGIA gives your game ready-made visual effects.**
> You can use it for free in a non-commercial game, or try it for 30 days for a commercial game. To keep using it commercially, you need its commercial license by keeping an active sponsorship or contributing to the project (Patron License), or by buying a permanent license for one version.
> **Cost:** I don't know the current price. Nothing will be bought without your approval.
> **Free alternative:** I can make these effects with Three.js, which is free to use in games you sell if I keep its license notice. Some effects would need extra work and might look a little different.
> Which would you like?
> - **Use LYGIA and follow its license**
> - **Use the free alternative**
> - **Decide later**

Be honest and neutral. Don't push the creator toward or away from any option, and never hide a license condition. If the resource failed its security audit, hasn't been checked, or has no license or an unclear license, say so in plain words, for example: *"I couldn't find a license for this, so I can't tell whether we're allowed to use it."* or *"This didn't pass my safety check."* Don't present such a resource as a verified option. It can become one after the license is confirmed or the safety problem is resolved (Protocols 3 and 20).

## 2. Record the choice

Before adding the resource, write the creator's choice to the game project file `LICENSE_CHOICES.json`, and add the resource to the Asset Ledger (Protocol 3). Record all three kinds of choice. If the creator decides later, don't add the resource; use a placeholder if needed and offer the card again only when the creator brings it up or wants to release something that needs it. If they choose the free alternative, keep the usual notices of that alternative.

For a resource the creator chooses, record:

- the source, version or pinned commit, license name and where the license text was read;
- the choice, its date, and the cost or steps explained to the creator;
- each obligation: exact attribution text, notices, sharing or source requirements, revenue or territory limits;
- for a trial, the start date, length and a reminder to buy or otherwise get permission before a commercial release;
- later, whether each obligation is met, with evidence.

Don't record receipts, payment details or personal information. Choosing a paid resource is not approval to spend money: buying anything still needs separate approval (Protocol 13). The creator can change their choice at any time; update the record and keep the earlier choice in the project's private work log.

Example record:

```json
{
  "schema_version": 1,
  "resources": [
    {
      "id": "lygia",
      "name": "LYGIA",
      "source_url": "https://github.com/patriciogonzalezvivo/lygia",
      "version": "<pinned version or commit>",
      "license": "Prosperity Public License 3.0.0",
      "license_status": "verified",
      "security_status": "unverified",
      "choice": "use",
      "chosen_on": "2027-01-01",
      "cost": "Current price unknown; keep an active sponsorship or contribute for the Patron License, or buy a permanent license for one version",
      "present_in_release": true,
      "reminder": "Get a commercial license before a commercial release",
      "obligations": [
        {
          "type": "commercial_license",
          "applies_to": "commercial",
          "description": "A commercial release needs the Patron License or a commercial license for this version.",
          "trial_start": "2027-01-01",
          "trial_days": 30,
          "permission": null
        },
        {
          "type": "notice",
          "applies_to": "always",
          "description": "Include the Prosperity Public License text (and the Patron License text too if using the Patron License) plus the contributor and source lines with every copy.",
          "met": false,
          "evidence": ""
        }
      ]
    }
  ]
}
```

Fill in the real values before release. `choice` is `use`, `free_alternative` or `decide_later`. `license_status` is `verified`, `unclear` or `none`. `security_status` is `clean`, `caution`, `failed` or `unverified`.

## 3. Check once at release

Before publishing or updating a public game, compare the release contents, including the Asset Ledger, with `LICENSE_CHOICES.json`. Add any missing resource and set `present_in_release` from what the build actually contains. Then run:

```bash
python3 gaming-reference/grok-bot-gamer/scripts/license_release_check.py LICENSE_CHOICES.json --release commercial
```

Use `--release noncommercial` only when the release is non-commercial under each recorded license. Sales, ads and in-game purchases usually make a game commercial; check the license's own definition. Recheck revenue caps against the current amount.

Obligation types are `commercial_license`, `attribution`, `notice`, `share_alike`, `copyleft`, `revenue_cap`, `territory`, `redistribution` and `other`. Each `applies_to` is `always`, `commercial` or `noncommercial`. No-obligation public-domain dedications (`CC0`, `CC0-1.0`, `Unlicense`, `0BSD`) may use an empty `"obligations": []` list.

- A `commercial_license` obligation needs a `permission` object for the releases it covers: `{"type": "purchased", "date": "2027-01-10", "version": "<same version as the resource>", "evidence": "Creator confirmed the purchase"}`. The type can also be `patron` or `written_permission`. A trial resource in a commercial build blocks shipping without this record, even while the trial is still running. Use the same type for non-commercial licenses: the resource can ship in a commercial game only after separate permission is recorded.
- Other obligations need `"met": true` and `"evidence"`. An attribution obligation also needs the exact credit in `"text"`. Optionally set `"file"` to a path relative to the project folder; the check then confirms that file contains `"text"`. For a copyleft or share-alike obligation, record how the required source or shared license was provided.
- A `revenue_cap` obligation can add numeric `"limit"` and `"current"` values. Going over the limit blocks shipping unless a matching `permission` is recorded.

The check blocks shipping while an obligation is unmet. It informs the creator; it doesn't nag. Run it silently, say nothing extra when it passes, and don't send repeated reminders during development. If it fails, show one calm card that explains what's missing in plain words, with the options to complete that step, switch resources, or release later.

When upgrading an existing game, don't delete or replace anything automatically. If the project already uses conditional resources, add their records and ask the creator with a card before changing them.
