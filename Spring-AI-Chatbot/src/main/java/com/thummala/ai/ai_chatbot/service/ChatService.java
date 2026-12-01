
package com.thummala.ai.ai_chatbot.service;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.session.SessionService;
import org.springframework.ai.session.advisor.SessionAdvisors;
import org.springframework.stereotype.Service;

@Service
public class ChatService {

    private final ChatClient chatClient;

    public ChatService(
            ChatClient.Builder chatClientBuilder,
            SessionService sessionService) {

        this.chatClient = chatClientBuilder
                .defaultAdvisors(
                        SessionAdvisors.builder(sessionService).build())
                .build();
    }

    public String chat(String message, String conversationId) {

        return chatClient.prompt()
                .user(message)
                .advisors(
                        SessionAdvisors.session(conversationId))
                .call()
                .content();
    }
}
