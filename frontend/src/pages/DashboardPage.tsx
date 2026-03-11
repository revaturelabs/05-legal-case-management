import { Typography, Grid, Card, CardContent } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import { useCaseList } from '../hooks/useCases';

export default function DashboardPage() {
  const { data, total, loading } = useCaseList({ page: 1, limit: 100 });

  const openCount = data.filter((c) => c.status === 'open').length;
  const activeCount = data.filter((c) => c.status === 'active').length;
  const pendingCount = data.filter((c) => c.status === 'pending').length;
  const closedCount = data.filter((c) => c.status === 'closed').length;

  const stats = [
    { label: 'Total Cases', value: total, color: '#1b5e20' },
    { label: 'Open', value: openCount, color: '#ed6c02' },
    { label: 'Active', value: activeCount, color: '#0288d1' },
    { label: 'Pending', value: pendingCount, color: '#f9a825' },
    { label: 'Closed', value: closedCount, color: '#757575' },
  ];

  return (
    <>
      <PageHeader title="Dashboard" />
      <Grid container spacing={3}>
        {stats.map((stat) => (
          <Grid item xs={12} sm={6} md={3} key={stat.label}>
            <Card>
              <CardContent>
                <Typography variant="subtitle2" color="text.secondary">
                  {stat.label}
                </Typography>
                <Typography variant="h4" sx={{ color: stat.color, mt: 1 }}>
                  {loading ? '...' : stat.value}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </>
  );
}
