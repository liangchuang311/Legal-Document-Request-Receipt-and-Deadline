import React from 'react';
import {
  Box,
  Typography,
  Chip,
  IconButton,
  Tooltip,
} from '@mui/material';
import {
  Edit as EditIcon,
  Delete as DeleteIcon,
  Visibility as ViewIcon,
} from '@mui/icons-material';
import { format } from 'date-fns';
import { StatusEnum, DocumentRequest } from '../../types';
import { statusColors } from '../../styles';

interface Props {
  data: DocumentRequest;
  onView?: (id: number) => void;
  onEdit?: (id: number) => void;
  onDelete?: (id: number) => void;
}

export const DocumentRequestCard: React.FC<Props> = ({
  data,
  onView,
  onEdit,
  onDelete,
}) => {
  const statusColor = statusColors[data.status] || '#9e9e9e';

  return (
    <Box
      sx={{
        bgcolor: 'background.paper',
        borderRadius: 1,
        p: 2,
        mb: 1.5,
        boxShadow: '0 1px 4px rgba(0,0,0,0.08)',
        borderLeft: `4px solid ${statusColor}`,
        transition: 'all 0.2s',
        '&:hover': {
          boxShadow: '0 4px 12px rgba(0,0,0,0.12)',
          transform: 'translateY(-2px)',
        },
      }}
    >
      <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
        <Typography variant="subtitle2" sx={{ fontWeight: 600, color: '#333' }}>
          {data.code}
        </Typography>
        <Chip
          label={data.status}
          size="small"
          sx={{
            bgcolor: `${statusColor}20`,
            color: statusColor,
            fontWeight: 500,
            fontSize: '0.75rem',
          }}
        />
      </Box>

      <Typography variant="body2" sx={{ mb: 1, color: '#666' }}>
        {data.name}
      </Typography>

      <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap', mb: 1.5 }}>
        {data.impact_scope && (
          <Chip
            label={data.impact_scope}
            size="small"
            variant="outlined"
            sx={{ fontSize: '0.7rem' }}
          />
        )}
        {data.responsible_name && (
          <Chip
            label={data.responsible_name}
            size="small"
            variant="outlined"
            sx={{ fontSize: '0.7rem' }}
          />
        )}
      </Box>

      {data.deadline && (
        <Typography variant="caption" sx={{ color: '#999', display: 'block' }}>
          截止: {format(new Date(data.deadline), 'yyyy-MM-dd HH:mm')}
        </Typography>
      )}

      <Box sx={{ display: 'flex', justifyContent: 'flex-end', mt: 1.5, gap: 0.5 }}>
        {onView && (
          <Tooltip title="查看详情">
            <IconButton size="small" onClick={() => onView(data.id)}>
              <ViewIcon fontSize="small" />
            </IconButton>
          </Tooltip>
        )}
        {onEdit && (
          <Tooltip title="编辑">
            <IconButton size="small" onClick={() => onEdit(data.id)}>
              <EditIcon fontSize="small" />
            </IconButton>
          </Tooltip>
        )}
        {onDelete && (
          <Tooltip title="删除">
            <IconButton size="small" onClick={() => onDelete(data.id)}>
              <DeleteIcon fontSize="small" />
            </IconButton>
          </Tooltip>
        )}
      </Box>
    </Box>
  );
};
