import { Metadata } from 'next';
import { FAQSection } from '@/components/FAQSection';

export const metadata: Metadata = {
  title: 'Preguntas Frecuentes — Filatelia Bolivia',
  description: 'Respuestas a dudas frecuentes sobre estado de conservación, modalidades de pago (QR bancario, tarjetas), disponibilidad, emisiones y pedidos.',
};

export default function FAQsPage() {
  return (
    <div className="animate-in fade-in duration-300">
      <FAQSection />
    </div>
  );
}
