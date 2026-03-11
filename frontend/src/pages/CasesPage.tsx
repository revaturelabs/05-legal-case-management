import { useState } from 'react';
import {
  Box,
  TextField,
  MenuItem,
  InputAdornment,
} from '@mui/material';
import SearchIcon from '@mui/icons-material/Search';
import PageHeader from '../components/layout/PageHeader';
import CaseList from '../components/cases/CaseList';
import { useCaseList } from '../hooks/useCases';
import { CASE_STATUSES, CASE_TYPES } from '../utils/constants';
import { useAuth } from '../context/AuthContext';

export default function CasesPage() {
  const { currentUser } = useAuth();
  const [page, setPage] = useState(1);
  const [limit, setLimit] = useState(10);
  const [status, setStatus] = useState('');
  const [caseType, setCaseType] = useState('');
  const [search, setSearch] = useState('');

  const { data, total, loading, error } = useCaseList({
    page,
    limit,
    status: status || undefined,
    case_type: caseType || undefined,
    search: search || undefined,
  });

  const canCreate = currentUser?.role === 'admin' || currentUser?.role === 'attorney';

  return (
    <>
      <PageHeader
        title="Cases"
        actionLabel={canCreate ? 'New Case' : undefined}
        actionPath={canCreate ? '/cases/new' : undefined}
      />
      <Box sx={{ display: 'flex', gap: 2, mb: 2, flexWrap: 'wrap' }}>
        <TextField
          size="small"
          placeholder="Search cases..."
          value={search}
          onChange={(e) => { setSearch(e.target.value); setPage(1); }}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <SearchIcon />
              </InputAdornment>
            ),
          }}
          sx={{ minWidth: 250 }}
        />
        <TextField
          select
          size="small"
          label="Status"
          value={status}
          onChange={(e) => { setStatus(e.target.value); setPage(1); }}
          sx={{ minWidth: 150 }}
        >
          <MenuItem value="">All</MenuItem>
          {CASE_STATUSES.map((s) => (
            <MenuItem key={s.value} value={s.value}>
              {s.label}
            </MenuItem>
          ))}
        </TextField>
        <TextField
          select
          size="small"
          label="Case Type"
          value={caseType}
          onChange={(e) => { setCaseType(e.target.value); setPage(1); }}
          sx={{ minWidth: 150 }}
        >
          <MenuItem value="">All</MenuItem>
          {CASE_TYPES.map((t) => (
            <MenuItem key={t.value} value={t.value}>
              {t.label}
            </MenuItem>
          ))}
        </TextField>
      </Box>
      <CaseList
        data={data}
        total={total}
        page={page}
        limit={limit}
        loading={loading}
        error={error}
        onPageChange={setPage}
        onLimitChange={(l) => { setLimit(l); setPage(1); }}
      />
    </>
  );
}
