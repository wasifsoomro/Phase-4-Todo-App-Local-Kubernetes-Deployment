'use client';

import { useState, useEffect, useRef } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/contexts/AuthContext';
import { TaskBoard } from '@/components/ui/task-board';
import { TaskForm } from '@/components/ui/task-form';
import { Button } from '@/components/ui/button';
import { Plus, Calendar, BarChart3, Sparkles } from 'lucide-react';
import { Navbar } from '@/components/navbar';
import { Sidebar } from '@/components/sidebar';
import { Sheet, SheetContent } from '@/components/ui/sheet';

import { Task } from '@/lib/task-types';
import { useTaskContext } from '@/contexts/TaskContext';

export default function TasksContent() {
  const router = useRouter();
  const { state: taskState, fetchTasks, createTask, updateTask, deleteTask, toggleTaskCompletion, updateTaskStatus, updateTaskPriority } = useTaskContext();
  const [showTaskForm, setShowTaskForm] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [filter, setFilter] = useState<{
    priority?: 'critical' | 'high' | 'medium' | 'low';
    status?: 'todo' | 'in-progress' | 'completed';
    tag?: string;
    dueDate?: string;
  }>({});
  const mainContentRef = useRef<HTMLDivElement>(null);
  const fetchCalledRef = useRef(false); // Ref to track if fetch has been called
  const { isAuthenticated, user, isLoading: authIsLoading } = useAuth();

  // Listen for the custom event to open the add task form
  useEffect(() => {
    // Only redirect to login if we've finished loading and user is definitely not authenticated
    // During loading, we should not redirect
    if (!authIsLoading && !isAuthenticated) {
      // User is not authenticated, redirect to login
      router.push('/login');
    } else if (isAuthenticated && user && user.id) {
      // Don't use the refresh mechanism that causes infinite loops
      // Just fetch tasks normally if not already fetched
      if (!fetchCalledRef.current) {
        fetchTasks(user.id);
        fetchCalledRef.current = true; // Mark that fetch has been called
      }
    }
  }, [isAuthenticated, authIsLoading, user, router]);

  // Focus management - when task form opens, focus on the main content area
  useEffect(() => {
    if (showTaskForm && mainContentRef.current) {
      mainContentRef.current.focus();
    }
  }, [showTaskForm]);

  // Create a ref to hold the current user
  const userRef = useRef(user);

  // Update the ref whenever user changes
  useEffect(() => {
    userRef.current = user;
  }, [user]);

  // Listen for the custom event to open the add task form
  useEffect(() => {
    const handleOpenAddTask = () => {
      setShowTaskForm(true);
    };

    window.addEventListener('open-add-task', handleOpenAddTask);

    return () => {
      window.removeEventListener('open-add-task', handleOpenAddTask);
    };
  }, []);

  // Debug logging for component lifecycle
  useEffect(() => {
    console.log("TasksContent component mounted, user:", user?.id);

    return () => {
      console.log("TasksContent component unmounting");
    };
  }, [user]);

  const handleCreateTask = async (taskData: { title: string; description?: string; priority?: string; dueDate?: string; tags?: string[]; estimatedTime?: number }) => {
    if (!user?.id) return;

    setIsSubmitting(true);
    try {
      await createTask(user.id, {
        title: taskData.title,
        description: taskData.description,
        priority: taskData.priority || 'medium'
      });

      setShowTaskForm(false);
    } catch (error) {
      console.error('Failed to create task:', error);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleUpdateTask = async (taskData: { title?: string; description?: string; completed?: boolean; priority?: string }) => {
    if (!editingTask || !user?.id) return;

    setIsSubmitting(true);
    try {
      await updateTask(user.id, editingTask.id, {
        title: taskData.title,
        description: taskData.description,
        completed: taskData.completed,
        priority: taskData.priority
      });

      setEditingTask(null);
      setShowTaskForm(false);
    } catch (error) {
      console.error('Failed to update task:', error);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleDeleteTask = async (id: number) => {
    if (!user?.id) return;

    if (window.confirm('Are you sure you want to delete this task?')) {
      try {
        await deleteTask(user.id, id);
      } catch (error) {
        console.error('Failed to delete task:', error);
      }
    }
  };

  const handleToggleTask = async (id: number, completed: boolean) => {
    if (!user?.id) return;

    try {
      await toggleTaskCompletion(user.id, id);
    } catch (error) {
      console.error('Failed to update task:', error);
    }
  };

  const handleStatusChange = async (id: number, newStatus: 'todo' | 'in-progress' | 'completed') => {
    if (!user?.id) return;

    try {
      // Save the status to localStorage so it persists after refresh
      if (typeof window !== 'undefined') {
        localStorage.setItem(`task-status-${id}`, newStatus);
      }

      await updateTaskStatus(user.id, id, newStatus);
    } catch (error) {
      console.error('Failed to update task status:', error);
    }
  };

  const handlePriorityChange = async (id: number, newPriority: 'critical' | 'high' | 'medium' | 'low') => {
    if (!user?.id) return;

    try {
      await updateTaskPriority(user.id, id, newPriority);
    } catch (error) {
      console.error('Failed to update task priority:', error);
    }
  };

  const handleEditTask = (id: number) => {
    const task = taskState.tasks.find(t => t.id === id);
    if (task) {
      setEditingTask(task);
      setShowTaskForm(true);
    }
  };

  const handleFilterChange = (newFilter: any) => {
    setFilter(newFilter);
  };

  // Keyboard navigation handlers
  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Escape') {
      setShowTaskForm(false);
      setEditingTask(null);
    }
  };

  // Calculate task statistics
  const totalTasks = taskState.tasks.length;
  const completedTasks = taskState.tasks.filter(task => task.completed).length;
  const pendingTasks = taskState.tasks.filter(task => !task.completed).length;


  // If still authenticating, show loading
  // if (authIsLoading) {
  //   return (
  //     <div className="min-h-screen flex items-center justify-center bg-background">
  //       <div className="text-center">
  //         <p className="text-lg">Authenticating...</p>
  //       </div>
  //     </div>
  //   );
  // }

  // If not authenticated and not loading, redirect will happen via useEffect
  if (!isAuthenticated) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-background">
        <div className="text-center">
          <p className="text-lg">Redirecting to login...</p>
        </div>
      </div>
    );
  }

  // Show loading spinner while loading tasks
  if (taskState.loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-background">
        <div className="text-center">
          <p className="text-lg">Loading your tasks...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-background via-muted/5 to-background">
      <Navbar />

      <div className="flex">
        {/* Desktop Sidebar */}
        <aside
          className="hidden md:block w-64 border-r bg-background p-4 h-[calc(100vh-4rem)] sticky top-16"
          role="navigation"
          aria-label="Main navigation"
        >
          <Sidebar />
        </aside>

        {/* Mobile Sidebar Sheet */}
        <Sheet open={sidebarOpen} onOpenChange={setSidebarOpen}>
          <SheetContent
            side="left"
            className="w-64 p-0 bg-background border-r border-border shadow-2xl"
            role="navigation"
            aria-label="Mobile navigation"
          >
            <Sidebar closeSidebar={() => setSidebarOpen(false)} />
          </SheetContent>
        </Sheet>

        {/* Main Content */}
        <main
          ref={mainContentRef}
          onKeyDown={handleKeyDown}
          tabIndex={-1}
          className="flex-1 md:ml-0"
        >
          <div className="container mx-auto py-8 px-4">
            {/* Header Section */}
            <div className="mb-8">
              <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
                <div>
                  <h1 className="text-3xl font-bold bg-gradient-to-r from-foreground to-muted-foreground bg-clip-text text-transparent">
                    My Tasks
                  </h1>
                  <p className="text-muted-foreground mt-1">
                    Stay organized and productive
                  </p>
                </div>
                <Button
                  onClick={() => setShowTaskForm(true)}
                  className="h-11 px-6 bg-gradient-to-r from-primary to-primary/90 hover:from-primary/90 hover:to-primary/80 transition-all duration-300 group"
                  aria-label="Add new task"
                  disabled={taskState.loading || !user?.id}
                >
                  <Plus className="h-4 w-4 mr-2" />
                  Add Task
                  <Sparkles className="h-4 w-4 ml-2 transition-transform group-hover:rotate-12" />
                </Button>
              </div>

              {/* Stats Cards */}
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
                <div className="bg-gradient-to-br from-card to-muted/30 p-5 rounded-xl border border-border/50">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-sm font-medium text-muted-foreground">Total Tasks</p>
                      <p className="text-2xl font-bold">{totalTasks}</p>
                    </div>
                    <div className="p-3 bg-primary/10 rounded-lg">
                      <BarChart3 className="h-5 w-5 text-primary" />
                    </div>
                  </div>
                </div>

                <div className="bg-gradient-to-br from-card to-muted/30 p-5 rounded-xl border border-border/50">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-sm font-medium text-muted-foreground">Completed</p>
                      <p className="text-2xl font-bold text-green-600">{completedTasks}</p>
                    </div>
                    <div className="p-3 bg-green-500/10 rounded-lg">
                      <Calendar className="h-5 w-5 text-green-600" />
                    </div>
                  </div>
                </div>

                <div className="bg-gradient-to-br from-card to-muted/30 p-5 rounded-xl border border-border/50">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-sm font-medium text-muted-foreground">Pending</p>
                      <p className="text-2xl font-bold text-orange-600">{pendingTasks}</p>
                    </div>
                    <div className="p-3 bg-orange-500/10 rounded-lg">
                      <Calendar className="h-5 w-5 text-orange-600" />
                    </div>
                  </div>
                </div>

                <div className="bg-gradient-to-br from-card to-muted/30 p-5 rounded-xl border border-border/50">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-sm font-medium text-muted-foreground">To Do</p>
                      <p className="text-2xl font-bold text-blue-600">{pendingTasks}</p>
                    </div>
                    <div className="p-3 bg-blue-500/10 rounded-lg">
                      <Calendar className="h-5 w-5 text-blue-600" />
                    </div>
                  </div>
                </div>
              </div>
            </div>

            {/* Task Board */}
            <TaskBoard
              tasks={taskState.tasks}
              loading={taskState.loading}
              onEdit={handleEditTask}
              onDelete={handleDeleteTask}
              onToggle={handleToggleTask}
              onStatusChange={handleStatusChange}
              onPriorityChange={handlePriorityChange}
              onAddTask={() => setShowTaskForm(true)}
              filter={filter}
              onFilterChange={handleFilterChange}
            />

            <TaskForm
              open={showTaskForm}
              onOpenChange={(open) => {
                setShowTaskForm(open);
                if (!open) {
                  setEditingTask(null);
                }
              }}
              task={editingTask || undefined}
              onSubmit={editingTask ? handleUpdateTask : handleCreateTask}
              loading={isSubmitting}
            />
          </div>
        </main>
      </div>
    </div>
  );
}