import { Drawer, List, ListItem, ListItemText } from '@mui/material';

const Sidebar = () => {
  return (
    <Drawer variant="permanent">
      <List>
        <ListItem button>
          <ListItemText primary="Interview Sessions" />
        </ListItem>
        <ListItem button>
          <ListItemText primary="Resume Analyzer" />
        </ListItem>
        <ListItem button>
          <ListItemText primary="Question Bank" />
        </ListItem>
        <ListItem button>
          <ListItemText primary="Settings" />
        </ListItem>
      </List>
    </Drawer>
  );
};

export default Sidebar;
