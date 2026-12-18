"""0b SSH quiz: reference answers (tuples list every accepted answer)."""
KEYGEN_COMMAND = "ssh-keygen -t ed25519"
NEVER_SHARE_FILE = ("id_ed25519", "~/.ssh/id_ed25519")
SHARE_WITH_GITHUB_FILE = ("id_ed25519.pub", "~/.ssh/id_ed25519.pub")
TEST_GITHUB_SSH = ("ssh -T git@github.com", "ssh -t git@github.com")
SSH_REMOTE_URL = ("git@github.com:meltingscales/MiloCyberCourse.git", "git@github.com:meltingscales/MiloCyberCourse",
                  "ssh://git@github.com/meltingscales/MiloCyberCourse.git")
SWITCH_REMOTE_TO_SSH = ("git remote set-url origin git@github.com:meltingscales/MiloCyberCourse.git",
                        "git remote set-url origin git@github.com:meltingscales/MiloCyberCourse")
PUBLIC_KEY_LEAKED = "a"
PRIVATE_KEY_LEAKED = "b"
