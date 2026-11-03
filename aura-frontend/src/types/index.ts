export interface User {
  id: string;
  email: string;
  name: string;
}

export interface InterviewSession {
  id: string;
  userId: string;
  date: string;
  transcript: string;
  score: number;
}
