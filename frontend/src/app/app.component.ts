import { Component, OnInit, ViewChild, ElementRef, AfterViewChecked } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ChatService, Message, Model } from './chat.service';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit, AfterViewChecked {
  @ViewChild('messagesContainer') private messagesContainer!: ElementRef;

  messages: Message[] = [];
  userInput = '';
  isLoading = false;
  models: Model[] = [];
  selectedModel = 'claude-sonnet-4-5-20250929';
  showModelSelector = false;
  isDarkMode = true;
  private shouldScrollToBottom = false;

  constructor(private chatService: ChatService) {}

  ngOnInit() {
    this.loadModels();
    this.loadDarkModePreference();
    // Add welcome message
    this.messages.push({
      role: 'assistant',
      content: 'Hello! I\'m your AI assistant. How can I help you today?',
      timestamp: new Date().toISOString()
    });
  }

  ngAfterViewChecked() {
    if (this.shouldScrollToBottom) {
      this.scrollToBottom();
      this.shouldScrollToBottom = false;
    }
  }

  loadModels() {
    this.chatService.getModels().subscribe({
      next: (response) => {
        this.models = response.models;
      },
      error: (error) => {
        console.error('Error loading models:', error);
      }
    });
  }

  sendMessage() {
    if (!this.userInput.trim() || this.isLoading) {
      return;
    }

    // Add user message
    const userMessage: Message = {
      role: 'user',
      content: this.userInput,
      timestamp: new Date().toISOString()
    };
    
    this.messages.push(userMessage);
    this.userInput = '';
    this.isLoading = true;
    this.shouldScrollToBottom = true;

    // Send to API
    this.chatService.sendMessage({
      messages: this.messages,
      model: this.selectedModel,
      max_tokens: 2048
    }).subscribe({
      next: (response) => {
        this.messages.push(response.message);
        this.isLoading = false;
        this.shouldScrollToBottom = true;
      },
      error: (error) => {
        console.error('Error sending message:', error);
        this.messages.push({
          role: 'assistant',
          content: 'Sorry, I encountered an error processing your request. Please try again.',
          timestamp: new Date().toISOString()
        });
        this.isLoading = false;
        this.shouldScrollToBottom = true;
      }
    });
  }

  clearChat() {
    this.messages = [{
      role: 'assistant',
      content: 'Chat cleared. How can I help you?',
      timestamp: new Date().toISOString()
    }];
  }

  toggleModelSelector() {
    this.showModelSelector = !this.showModelSelector;
  }

  selectModel(modelId: string) {
    this.selectedModel = modelId;
    this.showModelSelector = false;
  }

  getSelectedModelName(): string {
    const model = this.models.find(m => m.id === this.selectedModel);
    return model ? model.name : 'Select Model';
  }

  onKeyPress(event: KeyboardEvent) {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      this.sendMessage();
    }
  }

  toggleDarkMode() {
    this.isDarkMode = !this.isDarkMode;
    if (this.isDarkMode) {
      document.body.classList.add('dark-mode');
    } else {
      document.body.classList.remove('dark-mode');
    }
    localStorage.setItem('darkMode', this.isDarkMode.toString());
  }

  openApiDocs() {
    window.open('http://localhost:8000/docs', '_blank');
  }

  private loadDarkModePreference() {
    const savedPreference = localStorage.getItem('darkMode');
    if (savedPreference === 'false') {
      this.isDarkMode = false;
      document.body.classList.remove('dark-mode');
    } else {
      // Default to dark mode
      this.isDarkMode = true;
      document.body.classList.add('dark-mode');
    }
  }

  private scrollToBottom(): void {
    try {
      this.messagesContainer.nativeElement.scrollTop =
        this.messagesContainer.nativeElement.scrollHeight;
    } catch(err) {
      console.error('Error scrolling to bottom:', err);
    }
  }
}
