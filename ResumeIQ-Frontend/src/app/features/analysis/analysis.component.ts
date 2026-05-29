import { Component, OnInit, signal, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';
import { ReportService, Report } from '../../core/services/report.service';
import { ThemeService } from '../../shared/services/theme.service';
import { AuthService } from '../../core/services/auth.service';

@Component({
  selector: 'app-analysis',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './analysis.component.html',
  styleUrl: './analysis.component.scss'
})
export class AnalysisComponent implements OnInit {
  private route = inject(ActivatedRoute);
  private router = inject(Router);
  private reportService = inject(ReportService);
  private themeService = inject(ThemeService);
  private authService = inject(AuthService);

  theme = this.themeService.theme;
  user = this.authService.user;

  report = signal<Report | null>(null);
  loading = signal(true);
  error = signal<string | null>(null);

  ngOnInit(): void {
    const reportId = this.route.snapshot.paramMap.get('id');
    if (reportId) {
      this.loadReport(reportId);
    } else {
      this.router.navigate(['/dashboard']);
    }
  }

  loadReport(reportId: string): void {
    this.loading.set(true);
    this.error.set(null);

    this.reportService.getReport(reportId).subscribe({
      next: (report) => {
        this.report.set(report);
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set('Failed to load analysis report');
        this.loading.set(false);
        console.error(err);
      }
    });
  }

  getScoreColor(score: number): string {
    if (score >= 80) return 'success';
    if (score >= 60) return 'warning';
    return 'danger';
  }

  getScoreLabel(score: number): string {
    if (score >= 80) return 'Excellent';
    if (score >= 60) return 'Good';
    if (score >= 40) return 'Fair';
    return 'Needs Improvement';
  }

  toggleTheme(): void {
    this.themeService.toggleTheme();
  }

  logout(): void {
    this.authService.logout().subscribe();
  }

  formatDate(dateString: string): string {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'long',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  }
}
