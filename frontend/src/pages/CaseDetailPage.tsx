import { useParams } from 'react-router-dom';
import PageHeader from '../components/layout/PageHeader';
import CaseDetail from '../components/cases/CaseDetail';
import { useCaseDetail } from '../hooks/useCases';

export default function CaseDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { data, loading, error } = useCaseDetail(id);

  return (
    <>
      <PageHeader title="Case Details" />
      <CaseDetail data={data} loading={loading} error={error} />
    </>
  );
}
