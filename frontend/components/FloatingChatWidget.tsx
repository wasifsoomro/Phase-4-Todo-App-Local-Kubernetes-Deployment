'use client';

import { useState, useEffect, useRef } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { useTaskContext } from '@/contexts/TaskContext';
import { sendChatMessage } from '@/lib/chat-api';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Send, Bot, X } from 'lucide-react';
import { toast } from 'sonner';

interface Message {
  id: number;
  role: 'user' | 'assistant';
  content: string;
  createdAt: string;
}

interface FloatingChatWidgetProps {
  onTaskChange?: () => void; // Callback to notify parent when tasks are modified via chat
}

export const FloatingChatWidget = ({ onTaskChange }: FloatingChatWidgetProps = {}) => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<number | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const { isAuthenticated, token, user } = useAuth();
  const { fetchTasks } = useTaskContext();

  const toggleChat = () => {
    setIsOpen(!isOpen);
  };

  const handleSendMessage = async (onTaskChange?: () => void) => {
    if (!isAuthenticated || !user || !token) {
      console.log('Cannot send message: authentication required', {
        isAuthenticated,
        hasUser: !!user,
        hasToken: !!token
      });
      toast.error("Please log in to send messages");
      return;
    }

    if (!inputValue.trim()) {
      console.log('Cannot send message: no input value');
      return;
    }

    const message = inputValue.trim();

    // Clear input first to prevent duplicate submissions
    setInputValue('');

    // Add user message to the chat
    const userMessage: Message = {
      id: Date.now(),
      role: 'user',
      content: message,
      createdAt: new Date().toISOString(),
    };

    setMessages(prev => [...prev, userMessage]);
    setIsLoading(true);

    try {
      console.log('Sending chat message:', {
        userId: user.id,
        message,
        conversationId,
        hasToken: !!token
      });

      // Send message to backend
      const response = await sendChatMessage({
        userId: user.id.toString(), // Ensure userId is a string
        message,
        conversationId,
        authToken: token
      });

      console.log('Chat response received:', response);

      // Update conversation ID if it's the first message
      if (!conversationId) {
        setConversationId(response.conversation_id);
      }

      // Add assistant response to the chat
      const assistantMessage: Message = {
        id: Date.now() + 1,
        role: 'assistant',
        content: response.response,
        createdAt: new Date().toISOString(),
      };

      setMessages(prev => [...prev, assistantMessage]);

      // Check if any tool calls modified tasks and trigger refresh if needed
      const taskModifyingTools = ['add_task', 'complete_task', 'delete_task', 'update_task'];
      const hasTaskChangesFromTools = response.tool_results && Array.isArray(response.tool_results) &&
        response.tool_results.some((result: any) => {
          // Handle multiple possible formats of tool call names
          const toolCall = result.tool_call;
          if (!toolCall) return false;

          // Check different possible locations for the tool name
          const toolName = toolCall.name ||
                          (typeof toolCall === 'object' && 'name' in toolCall ? toolCall.name : null) ||
                          (toolCall.function ? toolCall.function.name : null);

          return taskModifyingTools.includes(toolName);
        });

      // Additional check: if the response contains keywords indicating a task operation
      const responseText = response.response?.toLowerCase() || '';
      const hasTaskKeywords = /task.*(added|created|deleted|removed|updated|completed|finished|marked as done)/.test(responseText);

      const hasTaskChanges = hasTaskChangesFromTools || hasTaskKeywords;

      if (hasTaskChanges) {
        console.log("Detected task changes, triggering refresh...");
        if (onTaskChange) {
          onTaskChange(); // Notify parent component to refresh tasks
        } else {
          // Use the TaskContext to refresh tasks directly
          console.log("Refreshing tasks via TaskContext");
          if (user?.id) {
            fetchTasks(user.id);
          }
        }
      } else {
        console.log("No task changes detected in response");
      }
    } catch (error) {
      console.error('Error sending message:', error);

      // Restore the message in the input field so user can try again
      setInputValue(message);

      // Add error message to the chat
      const errorMessage: Message = {
        id: Date.now() + 1,
        role: 'assistant',
        content: `Sorry, I encountered an error processing your request: ${error instanceof Error ? error.message : 'Unknown error'}. Please try again.`,
        createdAt: new Date().toISOString(),
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage(onTaskChange);
    }
  };

  // Close chat when user logs out
  useEffect(() => {
    if (!isAuthenticated) {
      setIsOpen(false);
      setMessages([]);
      setConversationId(null);
    }
  }, [isAuthenticated]);

  // Auto-scroll to bottom of messages
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  if (!isAuthenticated) {
    return null;
  }

  return (
    <>
      {/* Floating Chat Button */}
      {!isOpen && (
        <Button
          onClick={toggleChat}
          className="fixed bottom-6 right-6 z-50 rounded-full w-14 h-14 p-0 shadow-lg"
          aria-label="Open AI Assistant"
          size="icon"
        >
          <Bot className="h-6 w-6" />
        </Button>
      )}

      {/* Expanded Chat Widget */}
      {isOpen && (
        <div className="fixed bottom-6 right-6 z-50 w-80 h-[500px] flex flex-col">
          <Card className="flex-1 flex flex-col h-full shadow-xl border">
            <CardHeader className="p-3 pb-2">
              <div className="flex justify-between items-center">
                <CardTitle className="text-lg flex items-center gap-2">
                  <Bot className="h-5 w-5" />
                  AI Task Assistant
                </CardTitle>
                <Button
                  variant="ghost"
                  size="sm"
                  onClick={toggleChat}
                  className="h-8 w-8 p-0"
                  aria-label="Close chat"
                >
                  <X className="h-4 w-4" />
                </Button>
              </div>
            </CardHeader>
            <CardContent className="flex-1 flex flex-col p-0">
              <div className="flex-1 p-4 pt-0 overflow-y-auto max-h-[calc(500px-120px)]">
                <div className="space-y-4 py-4">
                  {messages.length === 0 ? (
                    <div className="text-center text-sm text-muted-foreground">
                      <p>Hello! I'm your AI assistant.</p>
                      <p className="mt-2">Ask me to manage your tasks:</p>
                      <ul className="list-disc list-inside mt-2 text-left text-xs">
                        <li>Add a task: "Add task to buy groceries"</li>
                        <li>List tasks: "Show my pending tasks"</li>
                        <li>Complete task: "Mark task 1 as done"</li>
                        <li>Delete task: "Delete task 2"</li>
                      </ul>
                    </div>
                  ) : (
                    messages.map((msg) => (
                      <div
                        key={msg.id}
                        className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
                      >
                        <div
                          className={`max-w-xs px-3 py-2 rounded-lg text-sm ${
                            msg.role === 'user'
                              ? 'bg-primary text-primary-foreground rounded-br-none'
                              : 'bg-secondary text-secondary-foreground rounded-bl-none'
                          }`}
                        >
                          <div className="whitespace-pre-wrap break-words">{msg.content}</div>
                        </div>
                      </div>
                    ))
                  )}
                  {isLoading && (
                    <div className="flex justify-start">
                      <div className="bg-secondary text-secondary-foreground px-3 py-2 rounded-lg rounded-bl-none max-w-xs text-sm">
                        <div className="flex space-x-1">
                          <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                          <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-75"></div>
                          <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-150"></div>
                        </div>
                      </div>
                    </div>
                  )}
                  <div ref={messagesEndRef} />
                </div>
              </div>
              <div className="p-4 border-t">
                <div className="flex space-x-2">
                  <Input
                    value={inputValue}
                    onChange={(e) => setInputValue(e.target.value)}
                    onKeyDown={handleKeyDown}
                    placeholder="Ask me to manage your tasks..."
                    disabled={isLoading}
                    className="flex-1 text-sm"
                  />
                  <Button
                    onClick={() => handleSendMessage(onTaskChange)}
                    disabled={isLoading || !inputValue.trim() || !isAuthenticated || !user || !token}
                    size="sm"
                    className="h-9"
                    title={!isAuthenticated || !user || !token ? "Please log in to send messages" : undefined}
                  >
                    <Send className="h-4 w-4" />
                  </Button>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>
      )}
    </>
  );
};