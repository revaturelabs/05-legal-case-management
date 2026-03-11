export interface Case {
  _id: string;
  case_number: string;
  title: string;
  client_name: string;
  case_type: string;
  description: string;
  assigned_attorney: string;
  status: string;
  filing_date: string;
  created_by: string;
  created_by_name: string;
  version: number;
  created_at: string;
  updated_at: string;
}

export interface CaseCreatePayload {
  title: string;
  client_name: string;
  case_type: string;
  description: string;
  assigned_attorney?: string;
  filing_date?: string;
}

export interface CaseUpdatePayload {
  title?: string;
  client_name?: string;
  case_type?: string;
  description?: string;
  assigned_attorney?: string;
  status?: string;
  version: number;
}

export interface CaseListParams {
  page?: number;
  limit?: number;
  status?: string;
  case_type?: string;
  assigned_attorney?: string;
  search?: string;
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: T[];
  pagination: {
    total: number;
    page: number;
    limit: number;
  };
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message: string;
}
