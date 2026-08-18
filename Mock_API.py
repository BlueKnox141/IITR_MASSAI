
class GenerateContentConfig:
    def __init__(self, system_instruction):
        self.system_instruction = system_instruction

class APIError(Exception):
    pass

class MockUsage:
    def __init__(self, total_tokens):
        self.total_token_count = total_tokens

class MockResponse:
    def __init__(self, text, total_tokens):
        self.text = text
        self.usage_metadata = MockUsage(total_tokens)

class MockModels:
    def generate_content(self, model, contents, config=None):
        summary = "Customer's app crashes when uploading profile photos over 5MB on both iOS and Android."
        return MockResponse(summary, 96)

class MockClient:
    def __init__(self):
        self.models = MockModels()

mock_client = MockClient()


def summarize_ticket(ticket_text, client=mock_client):
    try:
        response = client.models.generate_content(
            model="MockModel",
            contents=ticket_text,
            config=GenerateContentConfig(system_instruction=("Summarize ticket text. Keep to the output format strictly."))
        )
        return {
            "status": "success",
            "data": response.text,
            "tokens_used": response.usage_metadata.total_token_count
        }
    except APIError as e:
        return{
        "status": "error",
        "message": str(e)
        }
        pass

if __name__ == "__main__":
    sample_ticket = "Customer reports that the app crashes every time they try to upload a profile photo larger than 5MB. They've tried on both iOS and Android devices."
    print(summarize_ticket(sample_ticket))
