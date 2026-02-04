// frontend/src/types/index.ts

export interface Message {
  id: number;
  role: 'user' | 'assistant';
  content: string;
}

export interface Conversation {
  id: number;
  userId: string;
  createdAt: Date;
  updatedAt: Date;
}