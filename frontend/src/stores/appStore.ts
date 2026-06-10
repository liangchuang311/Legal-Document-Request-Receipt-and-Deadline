import { create } from 'zustand';
import {
  DocumentRequest,
  Deadline,
  MaterialList,
  TransferRecord,
  CompletionRateResponse,
  SummaryReportResponse,
  ExceptionResponse,
} from '../types';

interface AppState {
  documentRequests: DocumentRequest[];
  deadlines: Deadline[];
  materials: MaterialList[];
  transferRecords: TransferRecord[];
  completionRate: CompletionRateResponse | null;
  summaryReport: SummaryReportResponse | null;
  currentException: ExceptionResponse | null;
  selectedDocumentRequest: DocumentRequest | null;
  isLoading: boolean;
  error: string | null;

  setDocumentRequests: (docs: DocumentRequest[]) => void;
  setDeadlines: (deadlines: Deadline[]) => void;
  setMaterials: (materials: MaterialList[]) => void;
  setTransferRecords: (records: TransferRecord[]) => void;
  setCompletionRate: (rate: CompletionRateResponse) => void;
  setSummaryReport: (report: SummaryReportResponse) => void;
  setCurrentException: (exception: ExceptionResponse) => void;
  setSelectedDocumentRequest: (doc: DocumentRequest | null) => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;

  addDocumentRequest: (doc: DocumentRequest) => void;
  updateDocumentRequest: (id: number, doc: DocumentRequest) => void;
  removeDocumentRequest: (id: number) => void;

  addTransferRecord: (record: TransferRecord) => void;
}

export const useAppStore = create<AppState>((set) => ({
  documentRequests: [],
  deadlines: [],
  materials: [],
  transferRecords: [],
  completionRate: null,
  summaryReport: null,
  currentException: null,
  selectedDocumentRequest: null,
  isLoading: false,
  error: null,

  setDocumentRequests: (docs) => set({ documentRequests: docs }),
  setDeadlines: (deadlines) => set({ deadlines }),
  setMaterials: (materials) => set({ materials }),
  setTransferRecords: (records) => set({ transferRecords: records }),
  setCompletionRate: (rate) => set({ completionRate: rate }),
  setSummaryReport: (report) => set({ summaryReport: report }),
  setCurrentException: (exception) => set({ currentException: exception }),
  setSelectedDocumentRequest: (doc) => set({ selectedDocumentRequest: doc }),
  setLoading: (loading) => set({ isLoading: loading }),
  setError: (error) => set({ error }),

  addDocumentRequest: (doc) =>
    set((state) => ({
      documentRequests: [...state.documentRequests, doc],
    })),

  updateDocumentRequest: (id, updatedDoc) =>
    set((state) => ({
      documentRequests: state.documentRequests.map((doc) =>
        doc.id === id ? updatedDoc : doc
      ),
    })),

  removeDocumentRequest: (id) =>
    set((state) => ({
      documentRequests: state.documentRequests.filter((doc) => doc.id !== id),
    })),

  addTransferRecord: (record) =>
    set((state) => ({
      transferRecords: [...state.transferRecords, record],
    })),
}));
