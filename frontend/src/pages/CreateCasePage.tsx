import { useNavigate } from 'react-router-dom';
import { Snackbar, Alert } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import CaseForm from '../components/cases/CaseForm';
import { useCreateCase } from '../hooks/useCases';

export default function CreateCasePage() {
  const navigate = useNavigate();
  const { mutate, loading, error, success } = useCreateCase();

  const handleSubmit = async (data: any) => {
    await mutate(data);
  };

  return (
    <>
      <PageHeader title="Create Case" />
      <CaseForm onSubmit={handleSubmit} loading={loading} error={error} />
      <Snackbar
        open={success}
        autoHideDuration={2000}
        onClose={() => navigate('/cases')}
      >
        <Alert severity="success" variant="filled">
          Case created successfully!
        </Alert>
      </Snackbar>
    </>
  );
}
