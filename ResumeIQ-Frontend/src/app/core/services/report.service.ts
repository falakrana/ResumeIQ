import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../environments/environment';

export interface Report {
  _id: string;
  userId: string;
  resumeId?: string;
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
  jobDescription: string;
  resumeText: string;
  createdAt: string;
}

export interface ReportSummary {
  _id: string;
  atsScore: number;
  matchPercentage: number;
  interviewReadinessScore: number;
  createdAt: string;
}

export interface DashboardStats {
  totalAnalyses: number;
  averageAtsScore: number;
  bestResumeScore: number;
  recentReportsCount: number;
  totalResumes: number;
}

@Injectable({
  providedIn: 'root'
})
export class ReportService {
  private readonly API_URL = `${environment.apiUrl}/reports`;

  constructor(private http: HttpClient) {}

  getReports(
    skip: number = 0,
    limit: number = 20,
    sortBy: string = 'createdAt',
    sortOrder: string = 'desc'
  ): Observable<{ reports: Report[]; total: number; skip: number; limit: number }> {
    const params = new HttpParams()
      .set('skip', skip.toString())
      .set('limit', limit.toString())
      .set('sort_by', sortBy)
      .set('sort_order', sortOrder);

    return this.http.get<{ reports: Report[]; total: number; skip: number; limit: number }>(
      this.API_URL,
      { params }
    );
  }

  getReportsSummary(): Observable<{ reports: ReportSummary[] }> {
    return this.http.get<{ reports: ReportSummary[] }>(`${this.API_URL}/summary`);
  }

  getReport(reportId: string): Observable<Report> {
    return this.http.get<Report>(`${this.API_URL}/${reportId}`);
  }

  deleteReport(reportId: string): Observable<{ message: string }> {
    return this.http.delete<{ message: string }>(`${this.API_URL}/${reportId}`);
  }

  getDashboardStats(): Observable<DashboardStats> {
    return this.http.get<DashboardStats>(`${this.API_URL}/stats/dashboard`);
  }
}
