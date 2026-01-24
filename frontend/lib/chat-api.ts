/**
 * API client functions for chat endpoint
 */

interface ChatResponse {
  conversation_id: number;
  response: string;
  tool_calls: any[];
  tool_results: any[];
}

interface SendMessageParams {
  userId: string;
  message: string;
  conversationId?: number | null;
  authToken: string;
}

export const sendChatMessage = async ({
  userId,
  message,
  conversationId,
  authToken
}: SendMessageParams): Promise<ChatResponse> => {
  const requestBody: any = {
    message,
  };

  if (conversationId) {
    requestBody.conversation_id = conversationId;
  }

  try {
    // Use relative URL to ensure it works with proxy setup
    const response = await fetch(`/api/${userId}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authToken}`,
      },
      body: JSON.stringify(requestBody),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error('Error sending chat message:', error);
    throw error;
  }
};

/**
 * Create a new conversation
 */
export const createConversation = async (userId: string, authToken: string) => {
  try {
    // We can create a conversation by sending an initial message
    // The backend will create a new conversation if no conversation_id is provided
    return await sendChatMessage({
      userId,
      message: "Hello",
      conversationId: undefined,
      authToken
    });
  } catch (error) {
    console.error('Error creating conversation:', error);
    throw error;
  }
};

/**
 * Get conversation history (if needed for loading existing conversations)
 */
export const getConversationHistory = async (userId: string, conversationId: number, authToken: string) => {
  // This would typically be implemented as a separate endpoint
  // For now, we rely on the chat endpoint maintaining conversation context
  console.warn('getConversationHistory not implemented as separate endpoint');
  return [];
};