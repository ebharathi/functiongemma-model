from langchain_community.chat_models import ChatLlamaCpp

llm = ChatLlamaCpp(
    model_path="models/functiongemma-270m-it-Q4_K_M.gguf",
    temperature=0.2,
    max_tokens=256,
    n_ctx=32768,
    verbose=False,
)
