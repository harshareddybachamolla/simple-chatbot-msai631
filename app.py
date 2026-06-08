from aiohttp import web
import json

# Simple rule-based chatbot responses
def get_response(user_input):
    user_input = user_input.lower()

    if user_input in ["hi", "hello"]:
        return "Hello! How can I help you?"
    elif user_input == "help":
        return "I can respond to greetings, reverse text, and answer simple questions."
    elif user_input == "bye":
        return "Goodbye!"
    elif user_input.startswith("reverse "):
        return user_input.replace("reverse ", "")[::-1]
    else:
        return "Sorry, I didn't understand that. Try 'help'."

# Handle incoming messages
async def messages(request):
    try:
        body = await request.json()
        user_text = body.get("text", "")
        response_text = get_response(user_text)

        return web.json_response({
            "type": "message",
            "text": response_text
        })
    except Exception as e:
        return web.json_response({
            "type": "message",
            "text": "Error processing request."
        })

# Create app and route
app = web.Application()
app.router.add_post('/api/messages', messages)

if __name__ == '__main__':
    web.run_app(app, host='localhost', port=3978)