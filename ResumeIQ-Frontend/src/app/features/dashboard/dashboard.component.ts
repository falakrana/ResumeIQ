import { Component, OnInit, signal, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink, RouterLinkActive } from '@angular/router';
import { AuthService } from '../../core/services/auth.service';
import { ReportService, DashboardStats, ReportSummary } from '../../core/services/report.service';
import { ThemeService } from '../../shared/services/theme.service';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, RouterLink, RouterLinkActive],
  templateUrl: './dashboard.component.html',
  styleUrl: './dashboard.component.scss'
})
export class DashboardComponent implements OnInit {
  private authService = inject(AuthService);
  private reportService = inject(ReportService);
  private themeService = inject(ThemeService);

  // Safe to use inject() results immediately as field initializers
  user = this.authService.user;
  theme = this.themeService.theme;

  stats = signal<DashboardStats | null>(null);
  recentReports = signal<ReportSummary[]>([]);
  loading = signal(true);
  error = signal<string | null>(null);

  ngOnInit(): void {
    this.loadDashboardData();
  }

  loadDashboardData(): void {
    this.loading.set(true);
    this.error.set(null);

    this.reportService.getDashboardStats().subscribe({
      next: (stats) => this.stats.set(stats),
      error: (err) => {
        this.error.set('Failed to load dashboard statistics');
        console.error(err);
      }
    });

    this.reportService.getReportsSummary().subscribe({
      next: (response) => {
        this.recentReports.set(response.reports);
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set('Failed to load recent reports');
        this.loading.set(false);
        console.error(err);
      }
    });
  }

  toggleTheme(): void {
    this.themeService.toggleTheme();
  }

  logout(): void {
    this.authService.logout().subscribe();
  }

  getScoreColor(score: number): string {
    if (score >= 80) return 'success';
    if (score >= 60) return 'warning';
    return 'danger';
  }

  formatDate(dateString: string): string {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric'
    });
  }
}
