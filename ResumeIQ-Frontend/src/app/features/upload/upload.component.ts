import { Component, signal, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { ResumeService } from '../../core/services/resume.service';
import { AnalysisService } from '../../core/services/analysis.service';
import { ThemeService } from '../../shared/services/theme.service';
import { AuthService } from '../../core/services/auth.service';

@Component({
  selector: 'app-upload',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, RouterLink],
  templateUrl: './upload.component.html',
  styleUrl: './upload.component.scss'
})
export class UploadComponent {
  private fb = inject(FormBuilder);
  private resumeService = inject(ResumeService);
  private analysisService = inject(AnalysisService);
  private router = inject(Router);
  private themeService = inject(ThemeService);
  private authService = inject(AuthService);

  theme = this.themeService.theme;
  user = this.authService.user;

  analysisForm: FormGroup;
  selectedFile = signal<File | null>(null);
  uploadProgress = signal<number>(0);
  loading = signal(false);
  error = signal<string | null>(null);
  resumeText = signal<string>('');
  resumeId = signal<string | null>(null);

  constructor() {
    this.analysisForm = this.fb.group({
      jobDescription: ['', [Validators.required, Validators.minLength(50)]]
    });
  }

  onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files.length > 0) {
      const file = input.files[0];
      
      // Validate file type
      if (file.type !== 'application/pdf') {
        this.error.set('Please select a PDF file');
        return;
      }

      // Validate file size (10MB)
      if (file.size > 10485760) {
        this.error.set('File size must be less than 10MB');
        return;
      }

      this.selectedFile.set(file);
      this.error.set(null);
      this.uploadResume(file);
    }
  }

  uploadResume(file: File): void {
    this.loading.set(true);
    this.error.set(null);
    this.uploadProgress.set(0);

    this.resumeService.uploadResume(file).subscribe({
      next: (response) => {
        this.resumeText.set(response.extractedText);
        this.resumeId.set(response.resumeId);
        this.uploadProgress.set(100);
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set(err.error?.detail || 'Failed to upload resume. Please try again.');
        this.loading.set(false);
        this.selectedFile.set(null);
      }
    });
  }

  onSubmit(): void {
    if (this.analysisForm.invalid) {
      this.analysisForm.markAllAsTouched();
      return;
    }

    if (!this.resumeText()) {
      this.error.set('Please upload a resume first');
      return;
    }

    this.loading.set(true);
    this.error.set(null);

    const request = {
      resumeText: this.resumeText(),
      jobDescription: this.analysisForm.value.jobDescription,
      resumeId: this.resumeId() || undefined
    };

    this.analysisService.runAnalysis(request).subscribe({
      next: (response) => {
        this.router.navigate(['/analysis', response.reportId]);
      },
      error: (err) => {
        this.error.set(err.error?.detail || 'Analysis failed. Please try again.');
        this.loading.set(false);
      }
    });
  }

  removeFile(): void {
    this.selectedFile.set(null);
    this.resumeText.set('');
    this.resumeId.set(null);
    this.uploadProgress.set(0);
  }

  toggleTheme(): void {
    this.themeService.toggleTheme();
  }

  logout(): void {
    this.authService.logout().subscribe();
  }

  getFieldError(fieldName: string): string {
    const field = this.analysisForm.get(fieldName);
    if (field?.hasError('required')) {
      return 'Job description is required';
    }
    if (field?.hasError('minlength')) {
      return 'Job description must be at least 50 characters';
    }
    return '';
  }

  isFieldInvalid(fieldName: string): boolean {
    const field = this.analysisForm.get(fieldName);
    return !!(field?.invalid && (field?.dirty || field?.touched));
  }
}
