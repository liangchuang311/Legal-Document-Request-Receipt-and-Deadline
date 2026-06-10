import React, { useEffect } from 'react';
import { Outlet, useNavigate } from 'react-router-dom';
import {
  Box,
  AppBar,
  Toolbar,
  Typography,
  Drawer,
  List,
  ListItem,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  IconButton,
} from '@mui/material';
import {
  Dashboard as DashboardIcon,
  Description as DocIcon,
  Folder as FolderIcon,
  Schedule as ScheduleIcon,
  Warning as WarningIcon,
  Archive as ArchiveIcon,
  BugReport as DebugIcon,
  Menu as MenuIcon,
} from '@mui/icons-material';
import { useAppStore } from '../stores';
import { documentRequestApi, deadlineApi, materialListApi, calculationApi } from '../services';

const drawerWidth = 240;

const menuItems = [
  { text: '驾驶舱概览', icon: <DashboardIcon />, path: '/dashboard' },
  { text: '文档请求', icon: <DocIcon />, path: '/document-requests' },
  { text: '材料清单', icon: <FolderIcon />, path: '/materials' },
  { text: '截止日期', icon: <ScheduleIcon />, path: '/deadlines' },
  { text: '异常处理', icon: <WarningIcon />, path: '/exceptions' },
  { text: '结果归档', icon: <ArchiveIcon />, path: '/archive' },
  { text: '接口调试', icon: <DebugIcon />, path: '/debug' },
];

export const Layout: React.FC = () => {
  const navigate = useNavigate();
  const {
    setDocumentRequests,
    setDeadlines,
    setMaterials,
    setCompletionRate,
    setCurrentException,
    setLoading,
    setError,
  } = useAppStore();

  const loadData = async () => {
    setLoading(true);
    try {
      const [docs, dls, mats, rate, exception] = await Promise.all([
        documentRequestApi.getAll(),
        deadlineApi.getAll(),
        materialListApi.getAll(),
        calculationApi.getCompletionRate(),
        calculationApi.checkMaterialException(),
      ]);
      setDocumentRequests(docs);
      setDeadlines(dls);
      setMaterials(mats);
      setCompletionRate(rate);
      setCurrentException(exception);
    } catch (err) {
      setError('Failed to load data');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  return (
    <Box sx={{ display: 'flex' }}>
      <AppBar
        position="fixed"
        sx={{ zIndex: (theme) => theme.zIndex.drawer + 1 }}
      >
        <Toolbar>
          <IconButton
            color="inherit"
            edge="start"
            sx={{ mr: 2 }}
          >
            <MenuIcon />
          </IconButton>
          <Typography variant="h6" noWrap component="div" sx={{ flexGrow: 1 }}>
            法务文档请求收件与截止日期业务链路看板
          </Typography>
        </Toolbar>
      </AppBar>

      <Drawer
        variant="permanent"
        sx={{
          width: drawerWidth,
          flexShrink: 0,
          '& .MuiDrawer-paper': {
            width: drawerWidth,
            boxSizing: 'border-box',
          },
        }}
      >
        <Toolbar />
        <Box sx={{ overflow: 'auto' }}>
          <List>
            {menuItems.map((item) => (
              <ListItem key={item.text} disablePadding>
                <ListItemButton onClick={() => navigate(item.path)}>
                  <ListItemIcon>{item.icon}</ListItemIcon>
                  <ListItemText primary={item.text} />
                </ListItemButton>
              </ListItem>
            ))}
          </List>
        </Box>
      </Drawer>

      <Box
        component="main"
        sx={{ flexGrow: 1, bgcolor: 'background.default', minHeight: '100vh', pt: 8 }}
      >
        <Outlet context={{ reload: loadData }} />
      </Box>
    </Box>
  );
};

export default Layout;
