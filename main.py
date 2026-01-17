import pygame
import sys

# 游戏常量设置
BOARD_SIZE = 15
GRID_SIZE = 40
MARGIN = 30
SCREEN_WIDTH = BOARD_SIZE * GRID_SIZE + 2 * MARGIN
SCREEN_HEIGHT = BOARD_SIZE * GRID_SIZE + 2 * MARGIN
FPS = 60

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# 游戏状态
EMPTY = 0
BLACK_STONE = 1
WHITE_STONE = 2

class GobangGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Gobang")
        self.clock = pygame.time.Clock()
        self.reset_game()
    
    def reset_game(self):
        # 初始化棋盘，0表示空，1表示黑子，2表示白子
        self.board = [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.current_player = BLACK_STONE
        self.game_over = False
        self.winner = None
        self.font = pygame.font.Font(None, 36)
    
    def draw_board(self):
        # 绘制背景
        self.screen.fill((240, 217, 181))
        
        # 绘制网格线
        for i in range(BOARD_SIZE):
            # 绘制横线
            pygame.draw.line(
                self.screen, BLACK, 
                (MARGIN, MARGIN + i * GRID_SIZE), 
                (MARGIN + (BOARD_SIZE - 1) * GRID_SIZE, MARGIN + i * GRID_SIZE), 
                2
            )
            # 绘制竖线
            pygame.draw.line(
                self.screen, BLACK, 
                (MARGIN + i * GRID_SIZE, MARGIN), 
                (MARGIN + i * GRID_SIZE, MARGIN + (BOARD_SIZE - 1) * GRID_SIZE), 
                2
            )
        
        # 绘制星位点
        star_points = [(3, 3), (3, 11), (7, 7), (11, 3), (11, 11)]
        for x, y in star_points:
            pygame.draw.circle(
                self.screen, BLACK, 
                (MARGIN + x * GRID_SIZE, MARGIN + y * GRID_SIZE), 
                5
            )
        
        # 绘制棋子
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if self.board[row][col] != EMPTY:
                    color = BLACK if self.board[row][col] == BLACK_STONE else WHITE
                    pygame.draw.circle(
                        self.screen, color, 
                        (MARGIN + col * GRID_SIZE, MARGIN + row * GRID_SIZE), 
                        GRID_SIZE // 2 - 2
                    )
        
        # 显示当前玩家
        if not self.game_over:
            player_text = "Current Player: Black" if self.current_player == BLACK_STONE else "Current Player: White"
            text_surface = self.font.render(player_text, True, BLACK)
            self.screen.blit(text_surface, (10, 10))
        else:
            winner_text = "Black Wins!" if self.winner == BLACK_STONE else "White Wins!"
            text_surface = self.font.render(winner_text, True, RED)
            restart_text = self.font.render("Press R to Restart", True, BLACK)
            self.screen.blit(text_surface, (SCREEN_WIDTH // 2 - text_surface.get_width() // 2, MARGIN // 2))
            self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT - MARGIN))
    
    def get_board_pos(self, mouse_pos):
        # 将鼠标坐标转换为棋盘坐标
        x, y = mouse_pos
        col = round((x - MARGIN) / GRID_SIZE)
        row = round((y - MARGIN) / GRID_SIZE)
        
        # 检查是否在棋盘范围内
        if 0 <= col < BOARD_SIZE and 0 <= row < BOARD_SIZE:
            return row, col
        return None
    
    def make_move(self, row, col):
        # 检查落子是否合法
        if self.board[row][col] == EMPTY and not self.game_over:
            self.board[row][col] = self.current_player
            # 检查是否获胜
            if self.check_win(row, col):
                self.game_over = True
                self.winner = self.current_player
            else:
                # 切换玩家
                self.current_player = WHITE_STONE if self.current_player == BLACK_STONE else BLACK_STONE
            return True
        return False
    
    def check_win(self, row, col):
        # 检查横向
        count = 1
        # 向左检查
        for c in range(col - 1, -1, -1):
            if self.board[row][c] == self.current_player:
                count += 1
            else:
                break
        # 向右检查
        for c in range(col + 1, BOARD_SIZE):
            if self.board[row][c] == self.current_player:
                count += 1
            else:
                break
        if count >= 5:
            return True
        
        # 检查纵向
        count = 1
        # 向上检查
        for r in range(row - 1, -1, -1):
            if self.board[r][col] == self.current_player:
                count += 1
            else:
                break
        # 向下检查
        for r in range(row + 1, BOARD_SIZE):
            if self.board[r][col] == self.current_player:
                count += 1
            else:
                break
        if count >= 5:
            return True
        
        # 检查对角线1（左上到右下）
        count = 1
        # 左上
        for r, c in zip(range(row - 1, -1, -1), range(col - 1, -1, -1)):
            if self.board[r][c] == self.current_player:
                count += 1
            else:
                break
        # 右下
        for r, c in zip(range(row + 1, BOARD_SIZE), range(col + 1, BOARD_SIZE)):
            if self.board[r][c] == self.current_player:
                count += 1
            else:
                break
        if count >= 5:
            return True
        
        # 检查对角线2（右上到左下）
        count = 1
        # 右上
        for r, c in zip(range(row - 1, -1, -1), range(col + 1, BOARD_SIZE)):
            if self.board[r][c] == self.current_player:
                count += 1
            else:
                break
        # 左下
        for r, c in zip(range(row + 1, BOARD_SIZE), range(col - 1, -1, -1)):
            if self.board[r][c] == self.current_player:
                count += 1
            else:
                break
        if count >= 5:
            return True
        
        return False
    
    def run(self):
        while True:
            # 处理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # 左键点击
                        pos = self.get_board_pos(event.pos)
                        if pos:
                            row, col = pos
                            self.make_move(row, col)
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.reset_game()
            
            # 绘制棋盘
            self.draw_board()
            
            # 更新屏幕
            pygame.display.flip()
            
            # 控制帧率
            self.clock.tick(FPS)

def main():
    game = GobangGame()
    game.run()

if __name__ == "__main__":
    main()
