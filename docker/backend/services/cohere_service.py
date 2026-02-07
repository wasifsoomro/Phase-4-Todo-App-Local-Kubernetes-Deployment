import os
import cohere
from typing import Dict, Any, List
from dotenv import load_dotenv
from functools import lru_cache
import hashlib
import json

load_dotenv()

class CohereService:
    def __init__(self):
        self.api_key = os.getenv("COHERE_API_KEY")

        # Only initialize Cohere client if API key is provided
        if not self.api_key:
            print("WARNING: COHERE_API_KEY environment variable not set. AI features will be disabled.")
            print("For production, please set COHERE_API_KEY in your environment variables.")
            self.client = None
        else:
            try:
                self.client = cohere.Client(self.api_key)
            except Exception as e:
                print(f"WARNING: Could not initialize Cohere client: {e}. AI features will be disabled.")
                self.client = None

        self.model = os.getenv("COHERE_MODEL", "command-r-plus")  

        # Simple in-memory cache for frequently asked questions
        self.cache = {}

    def _generate_cache_key(self, message: str, conversation_history: List[Dict[str, str]], tools: List[Dict[str, Any]]) -> str:
        """
        Generate a cache key based on the input parameters
        """
        cache_input = {
            "message": message,
            "conversation_history": conversation_history or [],
            "tools": tools or []
        }

        # Create a hash of the input to use as cache key
        cache_str = json.dumps(cache_input, sort_keys=True)
        return hashlib.md5(cache_str.encode()).hexdigest()

    def chat_with_tools(self,
                       message: str,
                       conversation_history: List[Dict[str, str]] = None,
                       tools: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Send a chat request to Cohere with tool calling capability
        """
        # For performance optimization, try to use cached response for simple queries
        # Only cache if there are no tools (for simple questions) or if it's a repeated pattern
        cache_key = None
        if not tools or len(tools) == 0:  # Only cache simple queries without tools
            cache_key = self._generate_cache_key(message, conversation_history, tools)
            if cache_key in self.cache:
                return self.cache[cache_key]

        # Check if Cohere client is available
        if not self.client:
            print("Cohere client not available. Returning fallback response.")

            # Provide fallback responses based on the message
            if "hi" in message.lower() or "hello" in message.lower():
                fallback_response = {
                    "response_text": "Hello! I'm your AI assistant. I'm currently running in demo mode without AI capabilities. To enable full AI features, please set the COHERE_API_KEY environment variable.",
                    "tool_calls": [],
                    "finish_reason": "COMPLETE"
                }
            elif tools and len(tools) > 0:
                # If tools are requested but AI is not available, return a helpful message
                fallback_response = {
                    "response_text": "AI features are currently unavailable. The COHERE_API_KEY environment variable is not set. Please set it to enable AI-powered task management.",
                    "tool_calls": [],
                    "finish_reason": "COMPLETE"
                }
            else:
                fallback_response = {
                    "response_text": "I'm running in demo mode without AI capabilities. To enable full AI features, please set the COHERE_API_KEY environment variable.",
                    "tool_calls": [],
                    "finish_reason": "COMPLETE"
                }

            # Cache the fallback response
            if cache_key:
                self.cache[cache_key] = fallback_response

            return fallback_response

        try:
            # Prepare the chat history - Cohere expects 'USER' and 'CHATBOT' roles
            chat_history = []
            if conversation_history:
                for msg in conversation_history:
                    role = msg.get("role", "user")
                    # Convert to Cohere format: 'USER' or 'CHATBOT'
                    cohere_role = "USER" if role.lower() == "user" else "CHATBOT"
                    chat_history.append({
                        "role": cohere_role,
                        "message": msg.get("content", "")
                    })

            print(f"Making Cohere API call with model: {self.model}, message: {message}, tools: {len(tools) if tools else 0}")

            # Call Cohere with tool support
            if tools and len(tools) > 0:
                print(f"Calling Cohere API with {len(tools)} tools")
                # Use tool-calling version - using more compatible parameters
                response = self.client.chat(
                    model=self.model,
                    message=message,
                    chat_history=chat_history,  # Pass the full chat history
                    tools=tools
                )
            else:
                print("Calling Cohere API without tools")
                # Use basic chat version without tools for simple messages
                response = self.client.chat(
                    model=self.model,
                    message=message,
                    chat_history=chat_history  # Pass the full chat history
                )

            print(f"Cohere API call successful. Response type: {type(response)}, text length: {len(response.text) if response.text else 0}")

            result = {
                "response_text": response.text,
                "tool_calls": response.tool_calls if hasattr(response, 'tool_calls') else [],
                "finish_reason": response.finish_reason if hasattr(response, 'finish_reason') else None
            }

            print(f"Result prepared. Text: '{response.text[:50] + '...' if response.text else 'None'}'")

            # Cache the response if it's a simple query (no tools)
            tool_calls = result.get("tool_calls", [])
            if cache_key and (tool_calls is None or len(tool_calls) == 0):
                self.cache[cache_key] = result

            return result

        except Exception as e:
            import traceback
            error_msg = f"Error in Cohere API call: {str(e)}"
            error_msg += f"\nTraceback: {traceback.format_exc()}"
            print(error_msg)  # Log the error

            # For debugging: try a simple response instead of failing completely
            if "hi" in message.lower() or "hello" in message.lower():
                simple_response = {
                    "response_text": "Hello! I'm your AI assistant. How can I help you today?",
                    "tool_calls": [],
                    "finish_reason": "COMPLETE"
                }

                # Cache this response too
                if cache_key:
                    self.cache[cache_key] = simple_response

                return simple_response
            else:
                error_result = {
                    "error": error_msg,
                    "response_text": "Sorry, I'm having trouble connecting to the AI service right now. Please try again later.",
                    "tool_calls": []
                }

                # Cache error responses too to avoid repeated API calls on persistent errors
                if cache_key:
                    self.cache[cache_key] = error_result

                return error_result



