import os
from dotenv import load_dotenv

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface
from elevenlabs.types import ConversationConfig

# Load environment variables
load_dotenv()
AGENT_ID = os.getenv("AGENT_ID")
API_KEY = os.getenv("API_KEY")
USER_ID = os.getenv("USER_ID")

# Personalization
user_name = "Nikhil"
schedule = "Meeting with friends at the restaurant"
prompt = f"You are a helpful assistant. Your interlocutor has the following schedule: {schedule}."
first_message = f"Hello {user_name}, how can I help you today?"

# Override config for the agent
conversation_override = {
    "agent": {
        "prompt": {
            "prompt": prompt,
        },
        "first_message": first_message,
    },
}

# Conversation config with user_id
config = ConversationConfig(
    user_id=USER_ID,  # 👈 required now
    conversation_config_override=conversation_override,
    extra_body={},
    dynamic_variables={},
)

# Create ElevenLabs client
client = ElevenLabs(api_key=API_KEY)

# Setup conversation with callbacks
conversation = Conversation(
    client,
    AGENT_ID,
    config=config,
    requires_auth=True,
    audio_interface=DefaultAudioInterface(),
    callback_agent_response=lambda r: print(f"Agent: {r}"),
    callback_agent_response_correction=lambda o, c: print(f"Interrupted: {c}"),
    callback_user_transcript=lambda t: print(f"User: {t}"),
)

# Start the session
try:
    conversation.start_session()
except KeyboardInterrupt:
    print("\nStopping session...")
    conversation.stop_session()
