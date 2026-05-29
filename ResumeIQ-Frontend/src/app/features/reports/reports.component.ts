import { Component, OnInit, signal, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { ReportService, Report } from '../../core/services/report.service';
import { ThemeService } from '../../shared/services/theme.service';
import { AuthService } from '../../core/services/auth.service';

@Component({
  selector: 'app-reports',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './reports.component.html',
  styleUrl: './reports.component.scss'
})
export class ReportsComponent implements OnInit {
  private reportService = inject(ReportService);
  private themeService = inject(ThemeService);
  private authService = inject(AuthService);

  theme = this.themeService.theme;
  user = this.authService.user;

  reports = signal<Report[]>([]);
  loading = signal(true);
  error = signal<string | null>(null);
  total = signal(0);
  currentPage = signal(0);
  pageSize = 10;

  // Expose Math for template
  Math = Math;

  ngOnInit(): void {
    this.loadReports();
  }

  loadReports(): void {
    this.loading.set(true);
    this.error.set(null);

    const skip = this.currentPage() * this.pageSize;

    this.reportService.getReports(skip, this.pageSize, 'createdAt', 'desc').subscribe({
      next: (response) => {
        this.reports.set(response.reports);
        this.total.set(response.total);
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set('Failed to load reports');
        this.loading.set(false);
        console.error(err);
      }
    });
  }

  deleteReport(reportId: string, event: Event): void {
    event.preventDefault();
    event.stopPropagation();

    if (!confirm('Are you sure you want to delete this report?')) {
      return;
    }

    this.reportService.deleteReport(reportId).subscribe({
      next: () => {
        this.loadReports();
      },
      error: (err) => {
        this.error.set('Failed to delete report');
        console.error(err);
      }
    });
  }

  nextPage(): void {
    if ((this.currentPage() + 1) * this.pageSize < this.total()) {
      this.currentPage.set(this.currentPage() + 1);
      this.loadReports();
    }
  }

  previousPage(): void {
    if (this.currentPage() > 0) {
      this.currentPage.set(this.currentPage() - 1);
      this.loadReports();
    }
  }

  getScoreColor(score: number): string {
    if (score >= 80) return 'success';
    if (score >= 60) return 'warning';
    return 'danger';
  }

  toggleTheme(): void {
    this.themeService.toggleTheme();
  }

  logout(): void {
    this.authService.logout().subscribe();
  }

  formatDate(dateString: string): string {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric'
    });
  }
}
