import React from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Chip,
  Alert,
  AlertTitle,
  Button,
  List,
  ListItem,
  ListItemText,
  Divider,
} from '@mui/material';
import { ExceptionResponse } from '../../types';
import { riskColors } from '../../styles';

interface Props {
  exception: ExceptionResponse;
  onProcess?: () => void;
  onDismiss?: () => void;
}

export const ExceptionPanel: React.FC<Props> = ({
  exception,
  onProcess,
  onDismiss,
}) => {
  const severity =
    exception.exception_type === 'deadline_conflict'
      ? 'warning'
      : exception.exception_type === 'material_missing'
      ? 'error'
      : exception.exception_type === 'batch_conflict'
      ? 'warning'
      : exception.exception_type === 'multiple_exceptions'
      ? 'error'
      : 'info';

  return (
    <Card sx={{ mb: 2 }}>
      <CardContent>
        <Alert severity={severity} sx={{ mb: 2 }}>
          <AlertTitle sx={{ fontWeight: 600 }}>
            {getExceptionTitle(exception.exception_type)}
          </AlertTitle>
          {exception.responsible_person && (
            <Typography variant="body2">
              责任人: {exception.responsible_person}
            </Typography>
          )}
        </Alert>

        {exception.affected_objects.length > 0 && (
          <Box sx={{ mb: 2 }}>
            <Typography variant="subtitle2" sx={{ mb: 1 }}>
              影响对象:
            </Typography>
            <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>
              {exception.affected_objects.map((obj, idx) => (
                <Chip
                  key={idx}
                  label={obj}
                  size="small"
                  variant="outlined"
                  sx={{ fontSize: '0.75rem' }}
                />
              ))}
            </Box>
          </Box>
        )}

        {exception.suggested_next_steps.length > 0 && (
          <Box sx={{ mb: 2 }}>
            <Typography variant="subtitle2" sx={{ mb: 1 }}>
              建议下一步:
            </Typography>
            <List dense disablePadding>
              {exception.suggested_next_steps.map((step, idx) => (
                <ListItem key={idx} disablePadding sx={{ py: 0.5 }}>
                  <ListItemText
                    primary={`${idx + 1}. ${step}`}
                    primaryTypographyProps={{ variant: 'body2' }}
                  />
                </ListItem>
              ))}
            </List>
          </Box>
        )}

        <Divider sx={{ my: 2 }} />

        <Box sx={{ display: 'flex', gap: 1, justifyContent: 'flex-end' }}>
          {onDismiss && (
            <Button size="small" onClick={onDismiss}>
              忽略
            </Button>
          )}
          {onProcess && (
            <Button
              size="small"
              variant="contained"
              color={severity === 'error' ? 'error' : 'warning'}
              onClick={onProcess}
            >
              处理异常
            </Button>
          )}
        </Box>
      </CardContent>
    </Card>
  );
};

function getExceptionTitle(type: string | null): string {
  switch (type) {
    case 'material_missing':
      return '材料缺失';
    case 'deadline_conflict':
      return '截止期冲突';
    case 'batch_conflict':
      return '批次冲突';
    case 'multiple_exceptions':
      return '多项异常';
    default:
      return '异常提醒';
  }
}
