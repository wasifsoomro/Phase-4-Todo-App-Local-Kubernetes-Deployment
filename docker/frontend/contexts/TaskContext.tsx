'use client';

import React, { createContext, useContext, useReducer, ReactNode } from 'react';
import { Task } from '@/lib/task-types';
import { api } from '@/lib/api';

interface TaskState {
  tasks: Task[];
  loading: boolean;
  error: string | null;
}

type TaskAction =
  | { type: 'SET_TASKS'; payload: Task[] }
  | { type: 'ADD_TASK'; payload: Task }
  | { type: 'UPDATE_TASK'; payload: Task }
  | { type: 'DELETE_TASK'; payload: number }
  | { type: 'SET_LOADING'; payload: boolean }
  | { type: 'SET_ERROR'; payload: string | null };

const taskReducer = (state: TaskState, action: TaskAction): TaskState => {
  switch (action.type) {
    case 'SET_TASKS':
      return { ...state, tasks: action.payload, loading: false, error: null };
    case 'ADD_TASK':
      return {
        ...state,
        tasks: [...state.tasks, action.payload],
        loading: false,
        error: null
      };
    case 'UPDATE_TASK':
      return {
        ...state,
        tasks: state.tasks.map(task =>
          task.id === action.payload.id ? action.payload : task
        ),
        loading: false,
        error: null
      };
    case 'DELETE_TASK':
      return {
        ...state,
        tasks: state.tasks.filter(task => task.id !== action.payload),
        loading: false,
        error: null
      };
    case 'SET_LOADING':
      return { ...state, loading: action.payload };
    case 'SET_ERROR':
      return { ...state, error: action.payload, loading: false };
    default:
      return state;
  }
};

interface TaskContextType {
  state: TaskState;
  fetchTasks: (userId: string) => Promise<void>;
  createTask: (userId: string, taskData: any) => Promise<void>;
  updateTask: (userId: string, taskId: number, taskData: any) => Promise<void>;
  deleteTask: (userId: string, taskId: number) => Promise<void>;
  toggleTaskCompletion: (userId: string, taskId: number) => Promise<void>;
  updateTaskStatus: (userId: string, taskId: number, status: 'todo' | 'in-progress' | 'completed') => Promise<void>;
  updateTaskPriority: (userId: string, taskId: number, priority: 'critical' | 'high' | 'medium' | 'low') => Promise<void>;
}

const TaskContext = createContext<TaskContextType | undefined>(undefined);

export const TaskProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [state, dispatch] = useReducer(taskReducer, {
    tasks: [],
    loading: false,
    error: null,
  });

  const fetchTasks = async (userId: string) => {
    dispatch({ type: 'SET_LOADING', payload: true });
    try {
      const data = await api.getTasks(userId);

      // Transform backend tasks to UI format
      const uiTasks = data.map(task => ({
        id: task.id,
        user_id: task.user_id,
        title: task.title,
        description: task.description,
        completed: task.completed,
        status: task.completed ? 'completed' as const : 'todo' as const,
        priority: (task.priority || 'medium') as 'critical' | 'high' | 'medium' | 'low',
        dueDate: undefined,
        tags: [],
        estimatedTime: undefined,
        actualTimeSpent: undefined,
        timeLogged: [],
        dependencies: [],
        assignee: undefined,
        createdAt: task.created_at,
        updatedAt: task.updated_at
      }));

      dispatch({ type: 'SET_TASKS', payload: uiTasks });
    } catch (error) {
      dispatch({ type: 'SET_ERROR', payload: 'Failed to fetch tasks' });
      console.error('Failed to fetch tasks:', error);
    }
  };

  const createTask = async (userId: string, taskData: any) => {
    dispatch({ type: 'SET_LOADING', payload: true });
    try {
      const newTask = await api.createTask(userId, taskData);

      // Transform to UI format
      const uiTask = {
        id: newTask.id,
        user_id: newTask.user_id,
        title: newTask.title,
        description: newTask.description,
        completed: newTask.completed,
        status: newTask.completed ? 'completed' as const : 'todo' as const,
        priority: (newTask.priority || 'medium') as 'critical' | 'high' | 'medium' | 'low',
        dueDate: undefined,
        tags: [],
        estimatedTime: undefined,
        actualTimeSpent: undefined,
        timeLogged: [],
        dependencies: [],
        assignee: undefined,
        createdAt: newTask.created_at,
        updatedAt: newTask.updated_at
      };

      dispatch({ type: 'ADD_TASK', payload: uiTask });
    } catch (error) {
      dispatch({ type: 'SET_ERROR', payload: 'Failed to create task' });
      console.error('Failed to create task:', error);
    }
  };

  const updateTask = async (userId: string, taskId: number, taskData: any) => {
    dispatch({ type: 'SET_LOADING', payload: true });
    try {
      const updatedTask = await api.updateTask(userId, taskId, taskData);

      // Transform to UI format
      const uiTask = {
        id: updatedTask.id,
        user_id: updatedTask.user_id,
        title: updatedTask.title,
        description: updatedTask.description,
        completed: updatedTask.completed,
        status: updatedTask.completed ? 'completed' as const : 'todo' as const,
        priority: (updatedTask.priority || 'medium') as 'critical' | 'high' | 'medium' | 'low',
        dueDate: undefined,
        tags: [],
        estimatedTime: undefined,
        actualTimeSpent: undefined,
        timeLogged: [],
        dependencies: [],
        assignee: undefined,
        createdAt: updatedTask.created_at,
        updatedAt: updatedTask.updated_at
      };

      dispatch({ type: 'UPDATE_TASK', payload: uiTask });
    } catch (error) {
      dispatch({ type: 'SET_ERROR', payload: 'Failed to update task' });
      console.error('Failed to update task:', error);
    }
  };

  const deleteTask = async (userId: string, taskId: number) => {
    dispatch({ type: 'SET_LOADING', payload: true });
    try {
      await api.deleteTask(userId, taskId);
      dispatch({ type: 'DELETE_TASK', payload: taskId });
    } catch (error) {
      dispatch({ type: 'SET_ERROR', payload: 'Failed to delete task' });
      console.error('Failed to delete task:', error);
    }
  };

  const toggleTaskCompletion = async (userId: string, taskId: number) => {
    dispatch({ type: 'SET_LOADING', payload: true });
    try {
      const updatedTask = await api.toggleTaskCompletion(userId, taskId);

      // Transform to UI format
      const uiTask = {
        id: updatedTask.id,
        user_id: updatedTask.user_id,
        title: updatedTask.title,
        description: updatedTask.description,
        completed: updatedTask.completed,
        status: updatedTask.completed ? 'completed' as const : 'todo' as const,
        priority: (updatedTask.priority || 'medium') as 'critical' | 'high' | 'medium' | 'low',
        dueDate: undefined,
        tags: [],
        estimatedTime: undefined,
        actualTimeSpent: undefined,
        timeLogged: [],
        dependencies: [],
        assignee: undefined,
        createdAt: updatedTask.created_at,
        updatedAt: updatedTask.updated_at
      };

      dispatch({ type: 'UPDATE_TASK', payload: uiTask });
    } catch (error) {
      dispatch({ type: 'SET_ERROR', payload: 'Failed to update task' });
      console.error('Failed to update task:', error);
    }
  };

  const updateTaskStatus = async (userId: string, taskId: number, status: 'todo' | 'in-progress' | 'completed') => {
    dispatch({ type: 'SET_LOADING', payload: true });
    try {
      // Save status to localStorage
      if (typeof window !== 'undefined') {
        localStorage.setItem(`task-status-${taskId}`, status);
      }

      // Update completion status based on task status
      const completed = status === 'completed';
      const updatedTask = await api.updateTask(userId, taskId, { completed });

      // Transform to UI format
      const uiTask = {
        id: updatedTask.id,
        user_id: updatedTask.user_id,
        title: updatedTask.title,
        description: updatedTask.description,
        completed: updatedTask.completed,
        status: status,
        priority: (updatedTask.priority || 'medium') as 'critical' | 'high' | 'medium' | 'low',
        dueDate: undefined,
        tags: [],
        estimatedTime: undefined,
        actualTimeSpent: undefined,
        timeLogged: [],
        dependencies: [],
        assignee: undefined,
        createdAt: updatedTask.created_at,
        updatedAt: updatedTask.updated_at
      };

      dispatch({ type: 'UPDATE_TASK', payload: uiTask });
    } catch (error) {
      dispatch({ type: 'SET_ERROR', payload: 'Failed to update task status' });
      console.error('Failed to update task status:', error);
    }
  };

  const updateTaskPriority = async (userId: string, taskId: number, priority: 'critical' | 'high' | 'medium' | 'low') => {
    dispatch({ type: 'SET_LOADING', payload: true });
    try {
      const updatedTask = await api.updateTask(userId, taskId, { priority });

      // Transform to UI format
      const uiTask = {
        id: updatedTask.id,
        user_id: updatedTask.user_id,
        title: updatedTask.title,
        description: updatedTask.description,
        completed: updatedTask.completed,
        status: updatedTask.completed ? 'completed' as const : 'todo' as const,
        priority: priority,
        dueDate: undefined,
        tags: [],
        estimatedTime: undefined,
        actualTimeSpent: undefined,
        timeLogged: [],
        dependencies: [],
        assignee: undefined,
        createdAt: updatedTask.created_at,
        updatedAt: updatedTask.updated_at
      };

      dispatch({ type: 'UPDATE_TASK', payload: uiTask });
    } catch (error) {
      dispatch({ type: 'SET_ERROR', payload: 'Failed to update task priority' });
      console.error('Failed to update task priority:', error);
    }
  };

  return (
    <TaskContext.Provider value={{
      state,
      fetchTasks,
      createTask,
      updateTask,
      deleteTask,
      toggleTaskCompletion,
      updateTaskStatus,
      updateTaskPriority
    }}>
      {children}
    </TaskContext.Provider>
  );
};

export const useTaskContext = () => {
  const context = useContext(TaskContext);
  if (!context) {
    throw new Error('useTaskContext must be used within a TaskProvider');
  }
  return context;
};