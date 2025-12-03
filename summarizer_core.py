import requests
import json
from examples import EXAMPLES, show_examples, get_example


class TextSummarizer:
    def __init__(self, api_key):
        self.api_key = api_key
        self.api_url = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

    def summarize(self, text, max_length=130, min_length=30, return_dict=False):
        """
        Узагальнює текст за допомогою HuggingFace API

        Args:
            text (str): Текст для узагальнення
            max_length (int): Максимальна довжина резюме
            min_length (int): Мінімальна довжина резюме
            return_dict (bool): Якщо True, повертає словник, інакше рядок

        Returns:
            dict або str: Результат узагальнення
        """
        payload = {
            "inputs": text,
            "parameters": {
                "max_length": max_length,
                "min_length": min_length,
                "do_sample": False
            }
        }

        try:
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )

            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    summary = result[0].get('summary_text', '')
                    if return_dict:
                        return {
                            "success": True,
                            "summary": summary,
                            "error": None
                        }
                    else:
                        return summary
                else:
                    error_msg = "Unexpected API response format"
                    if return_dict:
                        return {
                            "success": False,
                            "summary": None,
                            "error": error_msg
                        }
                    else:
                        return f"Error: {error_msg}"

            elif response.status_code == 503:
                error_msg = "Model is loading, please try again in 20 seconds"
                if return_dict:
                    return {
                        "success": False,
                        "summary": None,
                        "error": error_msg
                    }
                else:
                    return f"Warning: {error_msg}"
            else:
                error_msg = f"API Error: {response.status_code}"
                if return_dict:
                    return {
                        "success": False,
                        "summary": None,
                        "error": error_msg
                    }
                else:
                    return f"Error: {error_msg}"

        except requests.exceptions.Timeout:
            error_msg = "Request timeout. Please try again."
            if return_dict:
                return {
                    "success": False,
                    "summary": None,
                    "error": error_msg
                }
            else:
                return f"Error: {error_msg}"
        except Exception as e:
            error_msg = str(e)
            if return_dict:
                return {
                    "success": False,
                    "summary": None,
                    "error": error_msg
                }
            else:
                return f"Error: {error_msg}"


def get_examples_list():
    """Повертає список доступних прикладів"""
    return list(EXAMPLES.items())


def get_example_by_key(key):
    """Повертає приклад за ключем"""
    return get_example(key)