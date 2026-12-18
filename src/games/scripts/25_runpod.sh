if [ ! -d "/workspace" ]; then
  echo "no workspace dir"
  exit

fi

echo "ln command"
ln -s /workspace /root/workspace
