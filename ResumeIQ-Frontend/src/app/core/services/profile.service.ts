import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../environments/environment';
import { User } from './auth.service';

export interface UpdateProfileRequest {
  name: string;
  email: string;
}

export interface ProfileStats {
  totalAnalyses: number;
  averageAtsScore: number;
  bestResumeScore: number;
  recentReportsCount: number;
  totalResumes: number;
}

@Injectable({
  providedIn: 'root'
})
export class ProfileService {
  private readonly API_URL = `${environment.apiUrl}/profile`;

  constructor(private http: HttpClient) {}

  getProfile(): Observable<User> {
    return this.http.get<User>(this.API_URL);
  }

  updateProfile(data: UpdateProfileRequest): Observable<User> {
    return this.http.put<User>(`${this.API_URL}/update`, data);
  }

  deleteAccount(): Observable<{ message: string }> {
    return this.http.delete<{ message: string }>(`${this.API_URL}/delete`);
  }

  getProfileStats(): Observable<ProfileStats> {
    return this.http.get<ProfileStats>(`${this.API_URL}/stats`);
  }
}
