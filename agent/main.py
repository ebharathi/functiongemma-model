from llama_cpp import Llama

MODEL_PATH = "models/functiongemma-270m-it-Q4_K_M.gguf"

llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=32768,
    n_threads=0,
    verbose=False,
)

prompt = (
    "You are a helpful assistant.Answer anything the user asks.\n"
    "User: Is quantization a technique to reduce precision?\n"
    "Assistant:"
)

out = llm(
    prompt,
    max_tokens=50,
    temperature=0.2,
    stop=["User:", "Assistant:"],
)

print(out["choices"][0]["text"].strip())
