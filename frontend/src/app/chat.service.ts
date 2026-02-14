import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface Message {
  role: 'user' | 'assistant';
  content: string;
  timestamp?: string;
}

export interface ChatRequest {
  messages: Message[];
  model?: string;
  max_tokens?: number;
}

export interface ChatResponse {
  message: Message;
  usage?: {
    input_tokens: number;
    output_tokens: number;
  };
}

export interface Model {
  id: string;
  name: string;
  description: string;
}

@Injectable({
  providedIn: 'root'
})
export class ChatService {
  private apiUrl = 'http://localhost:8000/api';

  constructor(private http: HttpClient) { }

  sendMessage(request: ChatRequest): Observable<ChatResponse> {
    return this.http.post<ChatResponse>(`${this.apiUrl}/chat`, request);
  }

  getModels(): Observable<{ models: Model[] }> {
    return this.http.get<{ models: Model[] }>(`${this.apiUrl}/models`);
  }
}
