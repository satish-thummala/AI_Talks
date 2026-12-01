package com.thummala.ai.ai_chatbot;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import org.springframework.ai.session.SessionService;
import org.springframework.ai.session.DefaultSessionService;
import org.springframework.ai.session.InMemorySessionRepository;

@SpringBootApplication
public class AiChatbotApplication {

	@Bean
	SessionService sessionService() {

		return DefaultSessionService.builder()
				.sessionRepository(
						InMemorySessionRepository.builder().build())
				.build();
	}

	public static void main(String[] args) {
		SpringApplication.run(AiChatbotApplication.class, args);
	}

}
