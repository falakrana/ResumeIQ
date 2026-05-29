import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../environments/environment';

export interface AnalysisRequest {
  resumeText: string;
  jobDescription: string;
  resumeId?: string;
}

export interface AnalysisResponse {
  atsScore: number;
  matchPercentage: number;
  interviewReadinessScore: number;
  missingSkills: string[];
  matchedSkills: string[];
  recommendedSkills: string[];
  strengths: string[];
  weaknesses: string[];
  aiSuggestions: string[];
  improvedSummary?: string;
  reportId: string;
}

export interface RewriteRequest {
  text: string;
  context?: string;
}

export interface RewriteResponse {
  original: string;
  rewritten: string;
}

@Injectable({
  providedIn: 'root'
})
export class AnalysisService {
  private readonly API_URL = `${environment.apiUrl}/analysis`;

  constructor(private http: HttpClient) {}

  runAnalysis(request: AnalysisRequest): Observable<AnalysisResponse> {
    return this.http.post<AnalysisResponse>(`${this.API_URL}/run`, request);
  }

  rewriteText(request: RewriteRequest): Observable<RewriteResponse> {
    return this.http.post<RewriteResponse>(`${this.API_URL}/rewrite`, request);
  }
}
