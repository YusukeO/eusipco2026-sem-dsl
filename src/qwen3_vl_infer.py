from pathlib import Path
from typing import Optional, List

from llamafactory.chat import ChatModel
from llamafactory.extras.misc import torch_gc


class Qwen3VLCodeGenerator:
    """
    Qwen3-VL (fine-tuned) を用いて、2値画像から DSL コードを生成するラッパ。

    - llamafactory.chat.ChatModel を使用。
    - 画像入力は chat(messages, images=[...]) 経由で渡す。
    """

    def __init__(self, model_dir: str, use_multi_gpu: bool = True):
        # train 時の設定に合わせる
        args = dict(
            model_name_or_path=model_dir,
            template="qwen3_vl",
            finetuning_type="full"
        )
        # Enable multi-GPU inference with device_map="auto"
        if use_multi_gpu:
            import torch
            if torch.cuda.device_count() > 1:
                args["infer_backend"] = "huggingface"
        self.chat_model = ChatModel(args)

    def _collect_text(self, responses: List) -> str:
        """
        ChatModel.chat(...) / stream_chat(...) が返すレスポンスから
        .response_text を取り出して 1 つの文字列にまとめる。
        """
        parts = []
        for resp in responses:
            # ChatModel 実装によっては resp.response_text が存在する
            text = getattr(resp, "response_text", None)
            if text is None:
                text = str(resp)
            parts.append(text)
        return "".join(parts)

    def generate_dsl(self, image_path: Path, system_prompt: Optional[str] = None) -> str:
        """
        1 枚の画像から DSL コードを生成。
        image_path: 256x256 の 2値画像(PNG) パス
        """
        user_instruction = (
            "You are given a binary SEM-like image. "
            "Generate the DSL v0.1 program that recreates this image. "
            "Output only the DSL code without any explanation."
        )

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": user_instruction})

        # 画像は list[str] で渡す
        responses = list(self.chat_model.chat(messages, images=[str(image_path)]))

        dsl_code = self._collect_text(responses)
        torch_gc()
        return dsl_code
