huggingface-cli login


mkdir -p models

huggingface-cli download \
  unsloth/functiongemma-270m-it-GGUF \
  --include "*Q4_K_M.gguf" \  
  --local-dir models \
  --local-dir-use-symlinks False

ls -lh models
