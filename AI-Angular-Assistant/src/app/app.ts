import { Component, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { AiService } from './services/ai.service';

interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
}

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [FormsModule, MatButtonModule, MatFormFieldModule, MatIconModule, MatInputModule],
  templateUrl: './app.html',
  styleUrl: './app.scss',
})
export class App {
  protected readonly title = 'AI Business Assistant';

  protected readonly draft = signal('');

  protected readonly messages = signal<ChatMessage[]>([]);

  conversationId = crypto.randomUUID();

  protected readonly suggestions = [
    'What is Artificial Intelligence?',
    'Explain Angular vs React',
    'How can AI help businesses?',
    'What is Machine Learning?',
  ];

  isLoading = signal(false);

  constructor(private aiService: AiService) {}

  selectPrompt(prompt: string) {
    this.draft.set(prompt);
  }

  sendMessage(): void {
    const message = this.draft().trim();

    if (!message || this.isLoading()) {
      return;
    }

    // Add the user's message to the conversation
    this.messages.update((current) => [
      ...current,
      {
        role: 'user',
        content: message,
      },
    ]);

    // Clear the input field
    this.draft.set('');

    // Start loading
    this.isLoading.set(true);

    // Call the Spring Boot backend through AiService
    this.aiService.sendMessage(message, this.conversationId).subscribe({
      next: (response) => {
        // Add the AI-generated response
        this.messages.update((current) => [
          ...current,
          {
            role: 'assistant',
            content: response.response,
          },
        ]);

        this.isLoading.set(false);
      },

      error: (error) => {
        console.error('Error communicating with AI backend:', error);

        this.messages.update((current) => [
          ...current,
          {
            role: 'assistant',
            content: 'Sorry, something went wrong. Please try again.',
          },
        ]);

        this.isLoading.set(false);
      },
    });
  }

  newChat() {
    this.messages.set([]);
    this.draft.set('');

    // Start a new conversation
    this.conversationId = crypto.randomUUID();
  }
}
