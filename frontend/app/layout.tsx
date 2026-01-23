import './globals.css';
import { ThemeProvider } from '@/components/theme-provider';
import { Toaster } from 'sonner';
import { AuthProvider } from '@/contexts/AuthContext';
import { TaskProvider } from '@/contexts/TaskContext';
// Import this to ensure all Tailwind classes are processed
import '@/app/tailwind-utils';
import { FloatingChatWidget } from '@/components/FloatingChatWidget';

export const metadata = {
  title: 'TaskFlow - Organize Your Life',
  description: 'A modern todo application to help you organize your life and manage tasks efficiently',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className="min-h-screen bg-background font-sans antialiased">
        <AuthProvider>
          <TaskProvider>
            <ThemeProvider
              attribute="class"
              defaultTheme="system"
              enableSystem
              disableTransitionOnChange
            >
              {children}
              <FloatingChatWidget />
              <Toaster richColors />
            </ThemeProvider>
          </TaskProvider>
        </AuthProvider>
      </body>
    </html>
  );
}
