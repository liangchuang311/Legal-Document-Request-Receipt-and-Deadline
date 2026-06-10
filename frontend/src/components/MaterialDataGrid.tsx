import React from 'react';
import { Box, Typography, Button, Snackbar, Alert } from '@mui/material';
import {
  DataGrid,
  GridColDef,
  GridRenderCellParams,
} from '@mui/x-data-grid';
import { format } from 'date-fns';
import { MaterialList } from '../../types';
import { statusColors } from '../../styles';

interface Props {
  rows: MaterialList[];
  loading?: boolean;
  onRefresh?: () => void;
  onEdit?: (id: number) => void;
  onDelete?: (id: number) => void;
}

export const MaterialDataGrid: React.FC<Props> = ({
  rows,
  loading,
  onRefresh,
  onEdit,
  onDelete,
}) => {
  const columns: GridColDef[] = [
    {
      field: 'code',
      headerName: '编号',
      width: 150,
      renderCell: (params: GridRenderCellParams) => (
        <Typography variant="body2" sx={{ fontWeight: 500 }}>
          {params.value}
        </Typography>
      ),
    },
    {
      field: 'name',
      headerName: '名称',
      width: 200,
    },
    {
      field: 'status',
      headerName: '状态',
      width: 120,
      renderCell: (params: GridRenderCellParams) => (
        <Box
          sx={{
            px: 1,
            py: 0.5,
            borderRadius: 1,
            bgcolor: `${statusColors[params.value as string] || '#9e9e9e'}20`,
            color: statusColors[params.value as string] || '#9e9e9e',
            fontWeight: 500,
            fontSize: '0.8rem',
          }}
        >
          {params.value}
        </Box>
      ),
    },
    {
      field: 'responsible_name',
      headerName: '负责人',
      width: 100,
    },
    {
      field: 'deadline',
      headerName: '截止时间',
      width: 160,
      renderCell: (params: GridRenderCellParams) =>
        params.value ? format(new Date(params.value as string), 'yyyy-MM-dd HH:mm') : '-',
    },
    {
      field: 'amount',
      headerName: '金额',
      width: 120,
      renderCell: (params: GridRenderCellParams) =>
        params.value ? `¥${(params.value as number).toLocaleString()}` : '-',
    },
    {
      field: 'quantity',
      headerName: '数量',
      width: 80,
    },
    {
      field: 'source_channel',
      headerName: '来源',
      width: 120,
    },
    {
      field: 'actions',
      headerName: '操作',
      width: 150,
      sortable: false,
      renderCell: (params: GridRenderCellParams) => (
        <Box sx={{ display: 'flex', gap: 0.5 }}>
          {onEdit && (
            <Button
              size="small"
              variant="outlined"
              onClick={() => onEdit(params.row.id)}
            >
              编辑
            </Button>
          )}
          {onDelete && (
            <Button
              size="small"
              variant="outlined"
              color="error"
              onClick={() => onDelete(params.row.id)}
            >
              删除
            </Button>
          )}
        </Box>
      ),
    },
  ];

  return (
    <Box sx={{ height: 400, width: '100%' }}>
      <DataGrid
        rows={rows}
        columns={columns}
        loading={loading}
        pageSizeOptions={[10, 25, 50]}
        initialState={{
          pagination: {
            paginationModel: { pageSize: 10 },
          },
        }}
        disableRowSelectionOnClick
      />
    </Box>
  );
};
