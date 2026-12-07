# Publishing the designs

From a reviewed checkout, run `python3 scripts/publish.py` to preview the public repository names. The CLI requires Python 3 and a GitHub CLI session for darthackerarth. Run `python3 scripts/publish.py --apply` to create each available name, add topics and open its design PR. Each new repository starts with GitHub's initial README on its default branch. Review the bilingual design in its PR.

Existing names are skipped regardless of visibility. If creation succeeds but a later operation fails, inspect the new repository and its refs and PRs before completing it manually. A subsequent run skips that repository.

In GitHub’s **Edit profile**, review the bio and add LinkedIn under social accounts. Suggested bio: “Computer Networks student at SENAI | Networks, systems administration and cloud | Full stack development at Space — Technology & Innovation”. Check the public profile after saving. Under **Customize your pins**, choose projects once they contain completed, publicly shareable work.

Run `python3 scripts/profile-settings.py` to preview the bio, profile repository description and topics. It preserves existing topics. Pass `--apply` only after reviewing the proposed values with the owner account. GitHub may require separate permissions for account and repository settings.
