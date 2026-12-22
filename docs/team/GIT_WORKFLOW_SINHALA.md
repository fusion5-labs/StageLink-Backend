# StageLink Backend — අලුත් GitHub repository එකක් සඳහා Git Guide (සිංහල)

මෙම package එක **අලුත්, හිස් GitHub repository එකක්** සඳහායි. පරණ `fusion5-backend-stagelink` repository එකට මේ සම්පූර්ණ stages apply කරන්න එපා.

## 1. නව GitHub repository එකක් සාදන්න

GitHub → New repository → ඔබ කැමති අලුත් නමක් දෙන්න. **Add a README**, **Add .gitignore**, **Choose a license** යන initialization options තෝරන්න එපා. හිස් repository එකක් සාදන්න. ඔබට ලැබෙන HTTPS URL එක `<NEW_REPOSITORY_URL>` වෙනුවට භාවිත කරන්න.

Mac Terminal එකේ:

```bash
cd "$HOME/Desktop"
git clone <NEW_REPOSITORY_URL>
cd <NEW_REPOSITORY_FOLDER>
git branch -M main
REPO="$(pwd)"
```

*Mac/Windows දෙකේම extracted member packages අලුත් Git repo එකෙන් පිටත තබන්න.*

## 2. Base — Initial first commit (Kodikara හෝ maintainer)

Master ZIP එක extract කරලා එහි `00_Base_Project_Scaffolding` folder එක සොයාගන්න. Mac:

```bash
BASE="$HOME/Downloads/StageLink_Backend_GitHub_Ready_5_Members/00_Base_Project_Scaffolding"
python3 "$BASE/apply_member.py" --repo "$REPO" --check
# CHECK PASSED / Conflicts: 0 නම් පමණයි
python3 "$BASE/apply_member.py" --repo "$REPO" --apply
cd "$REPO"
git status --short --untracked-files=all
```

The Base includes real configuration, initial README, project structure and feature folders. The full team showcase README is integrated into the root at Stage 05.

**මෙතැන `--apply` කළ පමණින් Git add/commit/push වෙන්නේ නැහැ.** ඔබ සූදානම් වූ පසු initial commit සඳහා:

```bash
git add -A
git commit -m "Initial StageLink backend scaffold"
git push -u origin main
```

## 3. Member 1 → 5 — අදාළ branch එකට සාමාජිකයාගේ සම්පූර්ණ code එක

**සෑම member කෙනෙකුම තමන්ට පෙර stage එක `main` එකට merge වූ පසු පමණක් වැඩ ආරම්භ කළ යුතුයි** (වෙනත් එකඟ වූ integration branch එකක් භාවිත කරනවා නම් එයට සාපේක්ෂවයි).

| Apply order | Member | Branch | ZIP/folder |
|---|---|---|---|
| 01 | Kodikara (Visitor/Customer) | `feature-visitor` | `01_Member1_Kodikara_Visitor_Customer` |
| 02 | Pabara (Artist/Talent) | `feature-artist` | `02_Member2_Pabara_Artist_Talent` |
| 03 | Disanayaka (Renter/Equipment) | `feature-renter` | `03_Member3_Disanayaka_Renter_Equipment` |
| 04 | Hesitha (Booking/Payments) | `feature-booking` | `04_Member4_Hesitha_Booking_Payments` |
| 05 | Hettiarachchi (Admin/AI) | `feature-admin` | `05_Member5_Hettiarachchi_Admin_AI` |

Mac Terminal එකේ, අදාළ memberගේ මැෂිමෙන්:

```bash
cd "/ABSOLUTE/PATH/TO/NEW_GIT_REPO"
git fetch origin
git switch main
git pull --ff-only origin main
# Change <MEMBER_BRANCH> to feature-visitor / feature-artist / ...
git switch -c <MEMBER_BRANCH>

REPO="$(git rev-parse --show-toplevel)"
PKG="/ABSOLUTE/PATH/TO/EXTRACTED/01_Member1_Kodikara_Visitor_Customer"
python3 "$PKG/apply_member.py" --repo "$REPO" --check
# Only if CHECK PASSED, Conflicts: 0
python3 "$PKG/apply_member.py" --repo "$REPO" --apply

git status --short --untracked-files=all
# VS Code Source Control (Cmd+Shift+G): stage-specific new and modified files here
```

`PKG` path සහ branch එක තමන්ගේ member number එකට වෙනස් කරන්න. **No Git push happens from these commands.** ඔබ සූදානම් වූ පසුව පමණක්:

```bash
git add -A
git commit -m "Implement member-owned backend features"
git push -u origin <MEMBER_BRANCH>
```

ඉන්පසු GitHub Pull Request එක `main` වෙත merge කරන්නේ code review එකෙන් පසුවයි. ඊළඟ member fresh `main` සිට branch එක සාදයි. **Member 4 (`feature-booking`) එක Member 3 merge කිරීමට පෙර apply කළොත් shared SHA conflicts ඇති වෙනවා.**

## 4. Windows PowerShell එකේ එම local apply

Member-specific extracted ZIP එකේ `apply_member.py` හි full path එක භාවිත කරන්න:

```powershell
$REPO = (git rev-parse --show-toplevel).Trim()
$PKG = "C:\Users\YOUR_USER\Downloads\StageLink_Backend_GitHub_Ready_5_Members\03_Member3_Disanayaka_Renter_Equipment"
py -3 "$PKG\apply_member.py" --repo "$REPO" --check
# Only after CHECK PASSED:
py -3 "$PKG\apply_member.py" --repo "$REPO" --apply
git status --short --untracked-files=all
```

PowerShell එකේ Git branch setup සඳහා:

```powershell
git fetch origin
git switch main
git pull --ff-only origin main
git switch -c feature-renter
```

## 5. Shared files — එක් member එකට අයිති code

- `backend/api/src/app.ts`: per-member controller registrations/imports; `shared_contributions/app_controller_registrations.ts.part`.
- `backend/prisma/schema.prisma`: per-member **actual full model source blocks**; `shared_contributions/prisma_models_owned.prisma.part`.
- `backend/worker/src/main.ts`: worker tasks for auth/media (Member 1), bookings (Member 4) and campaigns (Member 5), common core (Base); `worker_owned_calls.ts.part`.
- `shared_contributions/shared_patch_*.diff` හි පසුගිය stage එකෙන් ඊළඟ එකට shared code වෙනස්වූ exact diff තිබේ.

මේ snippets වෙනම `.ts` හෝ `.prisma` source files ලෙස repo එකට copy **කරන්න එපා**. සම්පූර්ණ `project/` stage overlay එක apply කළාම අවශ්‍ය shared executable files නිවැරදි sequence එකෙන් update වෙනවා. අතරමැදි stage වල complete build එකක් pass නොවීම සාමාන්‍යයි.

## 6. Final verification

Master ZIP එක extract කළ folder එකේ:

```bash
python3 verify_division.py
```

Expected: **`VERIFIED: ... GitHub-ready files ... 407 original source paths present.`**

Member 5 merge වූ පසු අලුත් repo එකේ full integrated backend තිබිය යුතුයි. Node.js **24.22.1+ / 24.x** භාවිත කර `backend/` folder එකෙන්:

```bash
npm ci
npm run db:generate
npm run typecheck
npm test
```

**Full repo preview:** `FULL_REPO_READY_TO_PUSH/` includes all 407 original source paths. 406 file hashes are unchanged; `README.md` is intentionally improved; the exact original README is preserved in `docs/reference/README_FROM_UPLOADED_SOURCE.md`.

**No automatic Git commits, pushes, force overwrites or production migrations are performed by these packages.**
