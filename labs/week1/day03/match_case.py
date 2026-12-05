responses = [{"type": "text", "content": "Hello from LLM"},
{"type": "error", "code": 1, "message": "Failed to answer"},
{"type": "text", "content": "Hello from the API"} ]

def handle_response(response):
  match response:
    case {"type": "text", "content": txt}:
      print(f"Success: {txt}")
    case {"type": "error", "code": failure_code, "message": failure_msg}:
      print(f"Failed: {failure_msg} with code: {failure_code}")
    case {"type": "text", "content": content}:
      print("f{Success: {content}")

for response in responses:
  handle_response(response)
