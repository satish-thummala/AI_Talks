import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface ChatRequest {
  message: string;
  conversationId: string;
}

export interface ChatResponse {
  response: string;
}

@Injectable({
  providedIn: 'root',
})
export class AiService {
  private readonly API_URL = 'http://localhost:8080/api/chat';

  constructor(private http: HttpClient) {}

  sendMessage(message: string, conversationId: string): Observable<ChatResponse> {
    const request: ChatRequest = {
      message,
      conversationId,
    };

    return this.http.post<ChatResponse>(this.API_URL, request);
  }
}
