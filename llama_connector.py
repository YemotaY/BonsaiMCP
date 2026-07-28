# llama_connector.py
from llama_cpp import Llama
import os
from safe_print import safePrint

sp = safePrint()
MODEL_PATH = "./model/Bonsai-8B-Q1_0.gguf"

class LlamaServer:
    def __init__(self):
        self.llm = Llama(
            model_path=MODEL_PATH,
            n_ctx=4096,
            n_threads=4,
            n_threads_batch=4,
            n_batch=512,
            n_gpu_layers=0,
            seed=-1,
            logits_all=False,
            verbose=False,
            use_mmap=True,
            use_mlock=False,
        )
        sp.log("===== LlamaServer initialisiert =====")

    def chat(self, messages, temperature=0.2, max_tokens=256):
        return self.llm.create_chat_completion(
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )["choices"][0]["message"]["content"]

    def stop(self):
        pass