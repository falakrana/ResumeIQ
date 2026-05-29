import { Injectable } from '@angular/core';
import { HttpClient, HttpEvent } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../environments/environment';

export interface Resume {
  _id: string;
  userId: string;
  fileName: string;
  extractedText: string;
  uploadedAt: string;
}

export interface ResumeUploadResponse {
  resumeId: string;
  fileName: string;
  extractedText: string;
  uploadedAt: string;
}

@Injectable({
  providedIn: 'root'
})
export class ResumeService {
  private readonly API_URL = `${environment.apiUrl}/resume`;

  constructor(private http: HttpClient) {}

  uploadResume(file: File): Observable<ResumeUploadResponse> {
    const formData = new FormData();
    formData.append('file', file);
    return this.http.post<ResumeUploadResponse>(`${this.API_URL}/upload`, formData);
  }

  getResumeHistory(): Observable<{ resumes: Resume[] }> {
    return this.http.get<{ resumes: Resume[] }>(`${this.API_URL}/history`);
  }

  getResume(resumeId: string): Observable<Resume> {
    return this.http.get<Resume>(`${this.API_URL}/${resumeId}`);
  }

  deleteResume(resumeId: string): Observable<{ message: string }> {
    return this.http.delete<{ message: string }>(`${this.API_URL}/${resumeId}`);
  }
}
