import { useState, useEffect, useCallback } from 'react';
import { casesApi } from '../api/casesApi';
import { Case, CaseListParams, CaseCreatePayload, CaseUpdatePayload } from '../types/case.types';

export function useCaseList(params: CaseListParams) {
  const [data, setData] = useState<Case[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await casesApi.list(params);
      setData(res.data);
      setTotal(res.pagination.total);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch cases');
    } finally {
      setLoading(false);
    }
  }, [JSON.stringify(params)]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, total, loading, error, refetch: fetch };
}

export function useCaseDetail(id: string | undefined) {
  const [data, setData] = useState<Case | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    if (!id) return;
    setLoading(true);
    setError(null);
    try {
      const res = await casesApi.getById(id);
      setData(res.data);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch case');
    } finally {
      setLoading(false);
    }
  }, [id]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, loading, error, refetch: fetch };
}

export function useCreateCase() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (payload: CaseCreatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await casesApi.create(payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to create case');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}

export function useUpdateCase() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (id: string, payload: CaseUpdatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await casesApi.update(id, payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to update case');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}
