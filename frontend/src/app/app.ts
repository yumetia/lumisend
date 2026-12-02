import { Component, inject, signal } from '@angular/core';
import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { FormsModule } from '@angular/forms';

const API = 'http://localhost:8000';

@Component({
  selector: 'app-root',
  imports: [FormsModule],
  templateUrl: './app.html',
})
export class App {
  private http = inject(HttpClient);

  userId = '';
  loading = signal(false);
  error = signal('');
  result = signal<any>(null);

  lookup() {
    this.loading.set(true);
    this.error.set('');
    this.result.set(null);

    this.http.get<any>(`${API}/discord/users/${this.userId.trim()}`).subscribe({
      next: (res) => {
        this.result.set(res);
        this.loading.set(false);
      },
      error: (err: HttpErrorResponse) => {
        this.error.set(
          err.status === 422
            ? 'The user ID must be digits only.'
            : 'Cannot reach the API. Is the backend running?'
        );
        this.loading.set(false);
      },
    });
  }
}
