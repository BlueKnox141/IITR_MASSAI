
class GenerateContentConfig:
    def __init__(self, temperature=None, max_output_tokens=None,
                 stop_sequences=None, http_options=None):
        self.temperature = temperature
        self.max_output_tokens = max_output_tokens
        self.stop_sequences = stop_sequences or []
        self.http_options = http_options

class HttpOptions:
    def __init__(self, timeout=None):
        self.timeout = timeout

class APIError(Exception):
    pass

class _Candidate:
    def __init__(self, finish_reason):
        self.finish_reason = finish_reason

class _Usage:
    def __init__(self, total_token_count):
        self.total_token_count = total_token_count

class _Response:
    def __init__(self, text, finish_reason, total_tokens):
        self.text = text
        self.candidates = [_Candidate(finish_reason)]
        self.usage_metadata = _Usage(total_tokens)

class _Models:
    def generate_content(self, model, contents, config=None):
        if not isinstance(config.stop_sequences, list):
            raise TypeError("stop_sequences must be a list")
        if config.http_options is None or config.http_options.timeout < 10000:
            raise APIError("Minimum allowed deadline is 10 seconds")
        if config.temperature is not None and config.temperature <= 0.2:
            raw = ("Thank you for reaching out. Your refund has been "
                   "processed as per policy. ###END###")
        else:
            raw = ("Hey there! Thanks so much for waiting - your refund "
                   "is all sorted now! ###END###")
        stopped = raw
        for seq in config.stop_sequences:
            if seq in raw:
                stopped = raw.split(seq)[0]
        return _Response(text=stopped.strip(), finish_reason="STOP", total_tokens=42)

class Client:
    def __init__(self, api_key=None):
        self.models = _Models()

client = Client(api_key="FAKE_KEY")
ticket_text = "My refund has not arrived yet, can you check the status?"

def draft_reply(ticket_text, strict=True):
    temp = 0.2 if strict else 1.5
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=f"Build prompt from {ticket_text}",
            config=GenerateContentConfig(
                temperature=temp,
                max_output_tokens=500,
                stop_sequences=["###END###"],
                http_options=HttpOptions(timeout=10000), 
            ),
        )
        return {
            "reply": response.text,       
            "finish_reason": response.candidates[0].finish_reason,
            "tokens": response.usage_metadata.total_token_count,
        }
    except APIError as e:
        print("error: ",e)
        pass  
    except Exception as e:
        return {
            "reply": response.text,
            "finish_reason": response.candidates[0].finish_reason,
            "tokens": response.usage_metadata.total_token_count,
        }
        pass  

if __name__ == "__main__":
    print(draft_reply(ticket_text, strict=True))
    print(draft_reply(ticket_text, strict=False))
