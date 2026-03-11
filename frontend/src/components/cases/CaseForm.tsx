import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import {
  Box,
  TextField,
  MenuItem,
  Button,
  CircularProgress,
  Alert,
} from '@mui/material';
import { CASE_TYPES } from '../../utils/constants';

const caseSchema = z.object({
  title: z.string().min(1, 'Title is required').max(200),
  client_name: z.string().min(1, 'Client name is required').max(200),
  case_type: z.string().min(1, 'Case type is required'),
  description: z.string().min(1, 'Description is required').max(5000),
  assigned_attorney: z.string().optional(),
  filing_date: z.string().optional(),
});

type CaseFormData = z.infer<typeof caseSchema>;

interface CaseFormProps {
  onSubmit: (data: CaseFormData) => Promise<void>;
  loading: boolean;
  error: string | null;
}

export default function CaseForm({ onSubmit, loading, error }: CaseFormProps) {
  const {
    control,
    handleSubmit,
    formState: { errors },
  } = useForm<CaseFormData>({
    resolver: zodResolver(caseSchema),
    defaultValues: {
      title: '',
      client_name: '',
      case_type: '',
      description: '',
      assigned_attorney: '',
      filing_date: new Date().toISOString().split('T')[0],
    },
  });

  return (
    <Box component="form" onSubmit={handleSubmit(onSubmit)} sx={{ maxWidth: 600 }}>
      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      <Controller
        name="title"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Case Title"
            fullWidth
            margin="normal"
            error={!!errors.title}
            helperText={errors.title?.message}
          />
        )}
      />

      <Controller
        name="client_name"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Client Name"
            fullWidth
            margin="normal"
            error={!!errors.client_name}
            helperText={errors.client_name?.message}
          />
        )}
      />

      <Controller
        name="case_type"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            select
            label="Case Type"
            fullWidth
            margin="normal"
            error={!!errors.case_type}
            helperText={errors.case_type?.message}
          >
            {CASE_TYPES.map((c) => (
              <MenuItem key={c.value} value={c.value}>
                {c.label}
              </MenuItem>
            ))}
          </TextField>
        )}
      />

      <Controller
        name="assigned_attorney"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Assigned Attorney"
            fullWidth
            margin="normal"
          />
        )}
      />

      <Controller
        name="filing_date"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Filing Date"
            type="date"
            fullWidth
            margin="normal"
            InputLabelProps={{ shrink: true }}
          />
        )}
      />

      <Controller
        name="description"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Description"
            fullWidth
            multiline
            rows={4}
            margin="normal"
            error={!!errors.description}
            helperText={errors.description?.message}
          />
        )}
      />

      <Button
        type="submit"
        variant="contained"
        sx={{ mt: 2 }}
        disabled={loading}
        startIcon={loading ? <CircularProgress size={20} /> : null}
      >
        {loading ? 'Creating...' : 'Create Case'}
      </Button>
    </Box>
  );
}
