import React from 'react';
import {
  Box,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Grid,
} from '@mui/material';
import { DocumentRequestCreate, Batch } from '../../types';

interface Props {
  open: boolean;
  onClose: () => void;
  onSubmit: (data: DocumentRequestCreate) => void;
  batches: Batch[];
  isLoading?: boolean;
}

export const DocumentRequestDialog: React.FC<Props> = ({
  open,
  onClose,
  onSubmit,
  batches,
  isLoading,
}) => {
  const [formData, setFormData] = React.useState<DocumentRequestCreate>({
    code: '',
    name: '',
    responsible_name: '',
    batch_id: undefined,
    impact_scope: '',
    deadline: '',
    description: '',
  });

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | { name?: string; value: unknown }>
  ) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = () => {
    onSubmit(formData);
    setFormData({
      code: '',
      name: '',
      responsible_name: '',
      batch_id: undefined,
      impact_scope: '',
      deadline: '',
      description: '',
    });
  };

  return (
    <Dialog open={open} onClose={onClose} maxWidth="sm" fullWidth>
      <DialogTitle>创建文档请求</DialogTitle>
      <DialogContent>
        <Grid container spacing={2} sx={{ mt: 1 }}>
          <Grid item xs={6}>
            <TextField
              fullWidth
              label="编号"
              name="code"
              value={formData.code}
              onChange={handleChange}
              required
            />
          </Grid>
          <Grid item xs={6}>
            <TextField
              fullWidth
              label="名称"
              name="name"
              value={formData.name}
              onChange={handleChange}
              required
            />
          </Grid>
          <Grid item xs={6}>
            <TextField
              fullWidth
              label="负责人"
              name="responsible_name"
              value={formData.responsible_name || ''}
              onChange={handleChange}
            />
          </Grid>
          <Grid item xs={6}>
            <FormControl fullWidth>
              <InputLabel>批次</InputLabel>
              <Select
                name="batch_id"
                value={formData.batch_id || ''}
                onChange={handleChange}
                label="批次"
              >
                <MenuItem value="">
                  <em>无</em>
                </MenuItem>
                {batches.map((batch) => (
                  <MenuItem key={batch.id} value={batch.id}>
                    {batch.code} - {batch.name}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>
          </Grid>
          <Grid item xs={6}>
            <TextField
              fullWidth
              label="影响范围"
              name="impact_scope"
              value={formData.impact_scope || ''}
              onChange={handleChange}
            />
          </Grid>
          <Grid item xs={6}>
            <TextField
              fullWidth
              label="截止时间"
              name="deadline"
              type="datetime-local"
              value={formData.deadline || ''}
              onChange={handleChange}
              InputLabelProps={{ shrink: true }}
            />
          </Grid>
          <Grid item xs={12}>
            <TextField
              fullWidth
              label="描述"
              name="description"
              value={formData.description || ''}
              onChange={handleChange}
              multiline
              rows={3}
            />
          </Grid>
        </Grid>
      </DialogContent>
      <DialogActions>
        <Button onClick={onClose}>取消</Button>
        <Button
          onClick={handleSubmit}
          variant="contained"
          disabled={!formData.code || !formData.name || isLoading}
        >
          创建
        </Button>
      </DialogActions>
    </Dialog>
  );
};
