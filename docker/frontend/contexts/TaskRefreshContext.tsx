'use client';

import { createContext, useContext, ReactNode, useCallback } from 'react';

interface TaskRefreshContextType {
  refreshTasks: () => void;
}

const TaskRefreshContext = createContext<TaskRefreshContextType | undefined>(undefined);

export function TaskRefreshProvider({
  children,
  onRefresh
}: {
  children: ReactNode;
  onRefresh: () => void;
}) {
  const refreshTasks = useCallback(() => {
    console.log("TaskRefreshContext: Calling refresh function");
    onRefresh();
  }, [onRefresh]);

  const value = {
    refreshTasks
  };

  return (
    <TaskRefreshContext.Provider value={value}>
      {children}
    </TaskRefreshContext.Provider>
  );
}

export function useTaskRefresh() {
  const context = useContext(TaskRefreshContext);
  if (context === undefined) {
    throw new Error('useTaskRefresh must be used within a TaskRefreshProvider');
  }
  return context;
}