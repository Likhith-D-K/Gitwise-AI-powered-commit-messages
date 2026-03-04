#!/bin/bash

HOOK_FILE=".git/hooks/prepare-commit-msg"

cat <<EOF > "$HOOK_FILE"
#!/bin/bash
# gitwise pre-commit hook

# Check if we are running in an interactive shell
if [ -t 0 ]; then
  # Only run if commit message is empty (e.g. not a merge or amend)
  if [ -z "\$(cat \$1)" ]; then
    gitwise --dry-run
  fi
fi
EOF

chmod +x "$HOOK_FILE"
echo "✅ Gitwise hook installed to $HOOK_FILE"
