import { Component, signal, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { ThemeService } from '../../shared/services/theme.service';

@Component({
  selector: 'app-landing',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './landing.component.html',
  styleUrl: './landing.component.scss'
})
export class LandingComponent {
  private themeService = inject(ThemeService);

  theme = this.themeService.theme;

  features = [
    {
      icon: '🎯',
      title: 'ATS Score Analysis',
      description: 'Get instant ATS compatibility scores and understand how well your resume passes automated screening systems.'
    },
    {
      icon: '📊',
      title: 'Job Match Percentage',
      description: 'See exactly how well your resume matches the job description with detailed percentage breakdowns.'
    },
    {
      icon: '🔍',
      title: 'Skill Gap Analysis',
      description: 'Identify missing skills and get recommendations on what to add to strengthen your application.'
    },
    {
      icon: '🤖',
      title: 'AI-Powered Suggestions',
      description: "Receive intelligent, actionable suggestions to improve your resume using advanced AI technology."
    },
    {
      icon: '📝',
      title: 'Resume Rewriter',
      description: "Transform your bullet points into professional, impactful statements that catch recruiters' attention."
    },
    {
      icon: '📈',
      title: 'Interview Readiness',
      description: 'Get a comprehensive score indicating your likelihood of landing an interview.'
    }
  ];

  howItWorks = [
    {
      step: '1',
      title: 'Upload Your Resume',
      description: 'Simply upload your resume in PDF format. Our system will extract and analyze the content.'
    },
    {
      step: '2',
      title: 'Paste Job Description',
      description: "Copy and paste the job description you're targeting for accurate matching analysis."
    },
    {
      step: '3',
      title: 'Get Instant Analysis',
      description: 'Receive comprehensive analysis including ATS score, skill gaps, and AI-powered suggestions.'
    },
    {
      step: '4',
      title: 'Download Report',
      description: 'Save your analysis report as PDF and track your improvements over time.'
    }
  ];

  faqs = [
    {
      question: 'What is an ATS score?',
      answer: 'ATS (Applicant Tracking System) score measures how well your resume is optimized for automated screening systems used by companies. A higher score means better chances of passing initial screening.',
      expanded: signal(false)
    },
    {
      question: 'How accurate is the analysis?',
      answer: 'Our AI-powered analysis uses advanced algorithms and is trained on thousands of successful resumes. While highly accurate, we recommend using it as a guide alongside professional judgment.',
      expanded: signal(false)
    },
    {
      question: 'Is my data secure?',
      answer: 'Yes! We take data security seriously. Your resumes and personal information are encrypted and stored securely. We never share your data with third parties.',
      expanded: signal(false)
    },
    {
      question: 'Can I analyze multiple resumes?',
      answer: 'Absolutely! You can upload and analyze as many resumes as you need. All your analyses are saved in your dashboard for easy access.',
      expanded: signal(false)
    },
    {
      question: 'What file formats are supported?',
      answer: 'Currently, we support PDF format for resume uploads. Make sure your PDF is text-based (not scanned images) for best results.',
      expanded: signal(false)
    }
  ];

  demoData = {
    atsScore: 85,
    matchPercentage: 82,
    interviewReadiness: 78,
    matchedSkills: ['Python', 'FastAPI', 'MongoDB', 'Docker', 'REST APIs'],
    missingSkills: ['Kubernetes', 'AWS', 'CI/CD'],
    suggestions: [
      'Add quantifiable achievements to your experience section',
      'Include relevant certifications if available',
      'Optimize keywords to match job description'
    ]
  };

  toggleTheme(): void {
    this.themeService.toggleTheme();
  }

  toggleFaq(faq: { expanded: ReturnType<typeof signal<boolean>> }): void {
    faq.expanded.set(!faq.expanded());
  }

  scrollToSection(sectionId: string): void {
    document.getElementById(sectionId)?.scrollIntoView({ behavior: 'smooth' });
  }
}
