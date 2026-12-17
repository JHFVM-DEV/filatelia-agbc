'use client';

import React, { useState } from 'react';
import { HelpCircle, ChevronDown, CheckCircle2, ShieldCheck, Mail } from 'lucide-react';

interface FAQItem {
  question: string;
  answer: string;
  category: string;
}

const FAQS: FAQItem[] = [
  { category: 'Estado de conservación', question: '¿Qué diferencia hay entre MN y MNH?', answer: 'MN indica un sello nuevo sin uso postal. MNH (Mint Never Hinged) precisa que conserva goma original sin huella de charnela. Consulte el estado descrito en la ficha de cada pieza.' },
  { category: 'Adquisiciones', question: '¿Dónde consulto la disponibilidad?', answer: 'La sección Disponibilidad de sellos muestra las piezas que pueden adquirirse. Patrimonio de sellos permite explorar también las emisiones sin existencias actuales.' },
  { category: 'Envíos', question: '¿Cómo consulto las opciones de entrega nacional e internacional?', answer: 'Consulte los destinos, costos y condiciones de envío al preparar su pedido o mediante los canales de atención publicados.' },
  { category: 'Colecciones', question: '¿Cómo encuentro una emisión para mi colección?', answer: 'Puede buscar por nombre o código, filtrar por temática y año de emisión, y ordenar desde las piezas más antiguas o más recientes.' },
  { category: 'Información de la pieza', question: '¿Qué valor facial se indica en los dípticos y trípticos?', answer: 'La ficha indica la suma de las denominaciones del conjunto completo mostrado en la imagen. El valor facial y el precio de venta son datos independientes.' },
  { category: 'Pedidos', question: '¿Dónde consulto el comprobante y el estado de mi pedido?', answer: 'Puede consultar sus adquisiciones y el estado de sus pedidos desde su cuenta.' },
];

export const FAQSection: React.FC = () => {
  const [openIdx, setOpenIdx] = useState<number | null>(0);

  const toggleAccordion = (idx: number) => {
    setOpenIdx(openIdx === idx ? null : idx);
  };

  return (
    <section id="faqs" className="relative overflow-hidden">
      {/* Header Banner - Amarillo Postal Dominante de Correos de Bolivia */}
      <div className="bg-[#FECC36] text-[#102542] py-14 border-b-2 border-[#E5B728] relative overflow-hidden shadow-sm">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 text-center">
          <div className="inline-flex items-center gap-2 px-3.5 py-1 rounded-full bg-[#102542] text-[#FECC36] text-xs font-bold tracking-wide mb-3 shadow-sm">
            <HelpCircle className="w-4 h-4 text-[#FECC36]" />
            <span>Respuestas Claras & Transparencia Oficial</span>
          </div>
          <h1 className="text-3xl sm:text-4xl lg:text-5xl font-black text-[#102542] tracking-tight">
            Preguntas Frecuentes de Coleccionistas
          </h1>
          <p className="mt-3 text-sm sm:text-base text-[#102542]/85 max-w-2xl mx-auto font-medium leading-relaxed">
            Información sobre estados de conservación, disponibilidad, emisiones y pedidos.
          </p>
        </div>
      </div>

      <div className="py-16 bg-[#FAF8F0] border-b border-[#E2DDD5]">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          {/* Accordion List */}
          <div className="space-y-3.5">
          {FAQS.map((faq, idx) => {
            const isOpen = openIdx === idx;
            return (
              <div
                key={idx}
                className={`bg-white rounded-2xl border-2 transition-all duration-200 overflow-hidden ${
                  isOpen ? 'border-[#FECC36] shadow-lg ring-2 ring-[#FECC36]/20' : 'border-[#E2DDD5] hover:border-[#FFE58C]'
                }`}
              >
                <button
                  onClick={() => toggleAccordion(idx)}
                  className="w-full px-6 py-5 text-left flex items-center justify-between gap-4 focus:outline-none cursor-pointer"
                >
                  <div className="flex items-start gap-3">
                    <span className={`text-xs font-black font-mono shrink-0 mt-0.5 px-2 py-0.5 rounded-md ${
                      isOpen ? 'bg-[#FECC36] text-[#102542]' : 'bg-slate-100 text-slate-600'
                    }`}>
                      0{idx + 1}.
                    </span>
                    <div>
                      <span className="text-[10px] font-bold text-[#8A6800] uppercase tracking-wider block mb-0.5">
                        {faq.category}
                      </span>
                      <h3 className="text-sm sm:text-base font-bold text-[#102542]">
                        {faq.question}
                      </h3>
                    </div>
                  </div>

                  <div className={`w-8 h-8 rounded-full flex items-center justify-center shrink-0 transition-transform duration-200 ${
                    isOpen ? 'bg-[#FECC36] text-[#102542] rotate-180 shadow-xs' : 'bg-slate-100 text-slate-500'
                  }`}>
                    <ChevronDown className="w-4 h-4" />
                  </div>
                </button>

                {isOpen && (
                  <div className="px-6 pb-5 pt-1 text-xs sm:text-sm text-slate-600 leading-relaxed border-t border-slate-100 bg-[#FAF8F0]/40 animate-in fade-in duration-200">
                    <p className="pl-6 border-l-3 border-[#FECC36]">
                      {faq.answer}
                    </p>
                  </div>
                )}
              </div>
            );
          })}
        </div>

        {/* Still Have Questions Box */}
        <div className="mt-12 bg-white rounded-2xl p-6 border-2 border-[#FFE58C] text-center flex flex-col sm:flex-row items-center justify-between gap-4 shadow-sm">
          <div className="text-left">
            <h4 className="font-bold text-sm text-[#102542] flex items-center gap-2">
              <Mail className="w-4 h-4 text-[#FECC36]" />
              ¿Tiene una consulta sobre un sello en particular?
            </h4>
            <p className="text-xs text-slate-500 mt-0.5">
              Nuestro equipo curatorial atiende consultas técnicas y tasaciones especializadas.
            </p>
          </div>
          <a
            href="mailto:filatelia@correosbolivia.gob.bo"
            className="px-5 py-2.5 rounded-xl bg-[#102542] hover:bg-[#2C63AC] text-[#FECC36] text-xs font-black transition whitespace-nowrap shadow-md hover:scale-105"
          >
            Contactar a Curaduría
          </a>
        </div>
      </div>
    </div>
  </section>
  );
};
