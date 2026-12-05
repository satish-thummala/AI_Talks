package com.thummala.ai.ai_chatbot.controller;

import com.thummala.ai.ai_chatbot.model.ChatRequest;
import com.thummala.ai.ai_chatbot.model.ChatResponse;
import com.thummala.ai.ai_chatbot.service.ChatService;

import jakarta.validation.Valid;

import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "http://localhost:4200")
public class ChatController {

    private final ChatService chatService;

    public ChatController(ChatService chatService) {
        this.chatService = chatService;
    }

    @PostMapping("/chat")
    public ChatResponse chat(
            @Valid @RequestBody ChatRequest request) {

        String aiResponse = chatService.chat(
                request.message(),
                request.conversationId());

        return new ChatResponse(aiResponse);
    }
}
